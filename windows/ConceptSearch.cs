// Keep the keystroke path free of PowerShell pipeline and regex work per entry.
// Windows PowerShell 5.1 ships the C# compiler used by Add-Type.
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;

public sealed class ConceptSearch
{
    static readonly Regex Separator = new Regex(@"[^\p{L}\p{Nd}]+");
    static readonly Regex Punctuation = new Regex(@"[^\p{L}\p{Nd}+*]");
    static readonly HashSet<string> Stop = new HashSet<string>((
        "what that this with when word term called does have from thing make like your about which where there their").Split(' '));
    static readonly HashSet<string> Short = new HashSet<string>((
        "hit lag aim map api hud fps bar bot mob npc sql url css dom ram vfx sfx dpi hdr rgb hzb tsr iou nms gpu cpu art ink key tap pad " +
        "ui hp mp xp aoe ttk dot dps run rig web bug app").Split(' '));

    static string Norm(string text) { return Punctuation.Replace(text.ToLowerInvariant(), ""); }
    static string Phrase(string text) { return Separator.Replace(text.ToLowerInvariant(), " ").Trim(); }

    static string Stem(string word)
    {
        if (word.Length < 4) return word;
        if (word.Length > 4 && word.EndsWith("ies", StringComparison.Ordinal)) return word.Substring(0, word.Length-3)+"y";
        if (word.EndsWith("sses", StringComparison.Ordinal)) return word.Substring(0, word.Length-2);
        if (word.EndsWith("s", StringComparison.Ordinal) && !word.EndsWith("ss", StringComparison.Ordinal) &&
            !word.EndsWith("us", StringComparison.Ordinal) && !word.EndsWith("is", StringComparison.Ordinal))
            return word.Substring(0, word.Length-1);
        return word;
    }

    static HashSet<string> Words(string phrase)
    {
        return new HashSet<string>(phrase.Split(' ').Where(w => (w.Length >= 4 || Short.Contains(w)) && !Stop.Contains(w)).Select(Stem));
    }

    sealed class Entry
    {
        public string Summary, Area;
        public string[] Names, Phrases;
        public HashSet<string> Tokens;

        public int Score(string query, string phrase, HashSet<string> tokens)
        {
            if (Names[0] == query) return 5000;
            int value = 0;
            foreach (string name in Names)
            {
                if (name == query) return 4000;
                if (name.StartsWith(query, StringComparison.Ordinal)) value = 3000;
                else if (value == 0 && name.Contains(query)) value = 2000;
            }
            if (value == 0 && (Summary.Contains(query) || Area.Contains(query))) value = 1000;
            foreach (string token in tokens) if (Tokens.Contains(token)) value++;
            foreach (string name in Phrases) if (phrase.Contains(name)) return value+4;
            return value;
        }
    }

    sealed class Clue
    {
        public int Documents;
        public readonly List<int> Named = new List<int>();
        public int? Label, Title; // -1 means the token belongs to several entries
    }
    readonly Dictionary<string,Clue> clues = new Dictionary<string,Clue>();
    readonly List<Entry> entries = new List<Entry>();

    public void Add(string term, string[] aliases, string area, string what, string say)
    {
        string[] names = new [] {term}.Concat(aliases ?? new string[0]).ToArray();
        string[] phrases = names.Select(Phrase).ToArray();
        int i = entries.Count;
        entries.Add(new Entry {
            Summary = Norm(what), Area = area.ToLowerInvariant(), Names = names.Select(Norm).ToArray(),
            Phrases = phrases.Where(p => p.Contains(" ")).Select(p => " "+p+" ").ToArray(),
            Tokens = Words(Phrase(string.Join(" ", names)+" "+what+" "+say))
        });
        foreach (string word in entries[i].Tokens)
        {
            Clue clue;
            if (!clues.TryGetValue(word, out clue)) clues[word] = clue = new Clue();
            clue.Documents++;
        }
        foreach (string word in Words(string.Join(" ", phrases))) clues[word].Named.Add(i);
        foreach (string word in Words(phrases[0]))
            clues[word].Title = clues[word].Title == null ? i : -1;
        foreach (string name in phrases.Where(p => !p.Contains(" ")))
        {
            Clue clue;
            if (clues.TryGetValue(Stem(name), out clue))
                clue.Label = clue.Label == null || clue.Label == i ? i : -1;
        }
    }

    // Break weak ties only. Keep this in sync with ConceptIndex.topic in Swift.
    static Clue Topic(Clue[] hits, int score)
    {
        var labels = hits.Where(c => c.Label.HasValue).ToArray();
        if (score == 1 && labels.Length == 1) return labels[0];
        if (hits.Length == 0) return null;
        int fewest = hits.Min(c => c.Documents);
        var rare = hits.Where(c => c.Documents == fewest).ToArray();
        if (rare.Length != 1) return null;
        Clue clue = rare[0];
        if (clue.Label.HasValue)
        {
            int distinct = hits.Count(c => c.Label.HasValue || c.Title >= 0);
            return distinct == 1 || clue.Named.Count == clue.Documents ? clue : null;
        }
        return hits.Count(c => c.Title.HasValue) == 1 ? clue : null;
    }

    int Literal(Clue clue, string phrase)
    {
        // Singularization can merge different spellings (iframe / iframes).
        var raw = new HashSet<string>(phrase.Split(' '));
        var exact = clue.Named.Where(i => raw.Contains(entries[i].Names[0])).ToArray();
        if (exact.Length > 0) return exact.Length == 1 ? exact[0] : -1;
        var aliases = clue.Named.Where(i => raw.Overlaps(entries[i].Names)).ToArray();
        return aliases.Length == 1 ? aliases[0] : -1;
    }

    public int[] Find(string text)
    {
        string query = Norm(text);
        if (query.Length == 0) return new int[0];
        string phrase = " "+Phrase(text)+" ";
        HashSet<string> tokens = Words(phrase);
        // Stable sorting preserves the author's order within a tie.
        var matches = entries.Select((e,i) => new {Index=i, Score=e.Score(query, phrase, tokens)})
            .Where(x => x.Score > 0).OrderByDescending(x => x.Score).ToArray();
        var result = matches.Select(x => x.Index);
        if (matches.Length > 1 && matches[0].Score <= 2 && matches[0].Score == matches[1].Score)
        {
            var hits = tokens.Where(clues.ContainsKey).Select(w => clues[w]).ToArray();
            var clue = Topic(hits, matches[0].Score);
            if (clue != null)
            {
                int pick = clue.Label == -1 ? Literal(clue, phrase) : (clue.Label ?? clue.Title ?? -1);
                if (pick < 0) return result.ToArray();
                var related = new HashSet<int>(hits.Where(c => c.Documents <= clue.Documents).SelectMany(c => c.Named));
                return result.OrderByDescending(i => i == pick ? 2 : related.Contains(i) ? 1 : 0).ToArray();
            }
        }
        return result.ToArray();
    }
}
