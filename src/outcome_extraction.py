"""
LLM-assisted outcome-phrase extraction for the DT-SDG 12/13 study.

For each document, extracts the finding-bearing sentences (those stating an
effect of digital transformation) and asks an LLM to return a single normalised
outcome phrase expressing the primary effect DT was found to produce. The phrases
are then clustered/grouped into the outcome typology reported in the paper.

This is a DESCRIPTIVE analysis (see manuscript Section 2.4-2.5); it is not a
validated classification and carries no kappa claim.

Usage:
    export ANTHROPIC_API_KEY=sk-ant-...
    python outcome_extraction.py --input df_documents.csv --output paper_outcomes_final.csv

Requires: anthropic, pandas
"""
import argparse, os, re, time, csv
import pandas as pd

try:
    import anthropic
except ImportError:
    raise SystemExit("pip install anthropic")

FINDING_CUE = re.compile(
    r"\b(we find|results show|results indicate|findings (show|indicate|suggest|reveal)|"
    r"this study (shows|finds|demonstrates)|demonstrat\w+ that|reveal\w* that|indicat\w* that|"
    r"show\w* that|suggest\w* that|evidence (shows|suggests)|confirm\w* that|"
    r"associated with|leads? to|results? in|contributes? to|enables?|drives?)\b", re.I)
EFFECT_VERB = re.compile(
    r"\b(improv|reduc|increas|decreas|enhanc|enabl|accelerat|lower|rais|boost|mitigat|"
    r"optim|strengthen|weaken|foster|facilitat|promot|hinder|constrain|diminish|amplif|"
    r"drive|achiev|deliver|generat|creat)\w*", re.I)

PROMPT = """You are analyzing a study on digital transformation and sustainability. \
Below are its key finding sentences. In 3-6 words, state the single primary OUTCOME \
that digital transformation was found to produce or influence - the effect, not the topic. \
Use the form "[verb] [object]", e.g. "reduced carbon intensity", "improved supply-chain \
visibility", "increased technology adoption". Do not name the industry or technology. \
Output ONLY the phrase.

Findings: {findings}"""


def finding_sentences(text: str) -> str:
    sents = re.split(r"(?<=[.!?])\s+", str(text))
    keep = [s.strip() for s in sents
            if 5 <= len(s.split()) <= 60 and FINDING_CUE.search(s) and EFFECT_VERB.search(s)]
    joined = " ".join(keep)
    return joined if len(joined.split()) >= 8 else str(text)[:1500]


def extract(input_csv: str, output_csv: str, model: str = "claude-haiku-4-5"):
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    df = pd.read_csv(input_csv)

    done = set()
    if os.path.exists(output_csv):
        done = set(pd.read_csv(output_csv)["paper_id"])
        print(f"resuming: {len(done)} already done")

    with open(output_csv, "a", newline="") as f:
        w = csv.writer(f)
        if not done:
            w.writerow(["paper_id", "outcome_phrase"])
        for _, row in df.iterrows():
            pid = row["paper_id"]
            if pid in done:
                continue
            findings = finding_sentences(row["text"])
            for attempt in range(3):
                try:
                    msg = client.messages.create(
                        model=model, max_tokens=20, temperature=0,
                        messages=[{"role": "user", "content": PROMPT.format(findings=findings)}])
                    phrase = msg.content[0].text.strip().lower().rstrip(".")
                    w.writerow([pid, phrase]); f.flush()
                    print(f"{pid}: {phrase}")
                    break
                except Exception as e:
                    if attempt == 2:
                        print(f"{pid}: FAILED ({e})")
                    time.sleep(2 ** attempt)
            time.sleep(0.3)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="df_documents.csv with paper_id,text")
    ap.add_argument("--output", default="paper_outcomes_final.csv")
    ap.add_argument("--model", default="claude-haiku-4-5")
    a = ap.parse_args()
    extract(a.input, a.output, a.model)
