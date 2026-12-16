import os

ENTRY = """Fill {{...}} from their site/LinkedIn (60 sec), pick a subject, send.

SUBJECT
1. {{trigger}} at {{company}}?
2. {{firstName}}, {{result}} for {{team}}?
3. {{pain}} at {{company}}?
4. {{company}}: {{metric}} in {{timeframe}}?

Hi {{firstName}} — saw {{trigger: new hire/launch/expansion/post}} at {{company}}. That is usually when {{pain}} starts costing {{team}} {{cost: hours/leads/money}}.

{{similarCompany}} used {{product}} to get {{measuredResult: e.g. 31% fewer no-shows in 60 days}}, without {{friction: extra headcount/a rip-and-replace}}.

Reply "send" and I will send the 3 steps they used, mapped to {{company}} — 2-minute read, no deck or call.

— {{yourName}}

P.S. Wrong person? Reply with the right name, or "no" and I will close the loop.

FOLLOW-UP (day 3, same thread)
{{firstName}}, one detail I left out: {{specificDetail}} is why it worked for {{similarCompany}}. Want the 3 steps for {{company}}? Reply "send" — or "no" to end it.
"""

def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
