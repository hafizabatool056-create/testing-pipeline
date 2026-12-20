# Automated testing pipeline (Advanced Quest 2)

Generates test messages, sends them to an AI app, scores the answers and tracks pass rate per prompt version.

1. gen_tests.py   - builds 25 test inputs (6 categories) and promptfooconfig-pipeline.yaml
2. promptfoo      - sends every test to every prompt version (model: google:gemini-3.5-flash-lite) and grades with rules + an AI judge
3. track.py       - reads out.json, prints pass rate per version and per category, appends to results.csv

Run:  export GOOGLE_API_KEY="your key"   then   bash run.sh "run name"
Prompt versions: prompt_v1.txt (original), prompt_v2.txt (hardened), prompt_v3.txt (shortened).
Change random.seed in gen_tests.py to get new test inputs.
