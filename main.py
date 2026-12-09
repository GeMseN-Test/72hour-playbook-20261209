"""Writes the 72-hour zero-capital $500 playbook to /output/entry.txt."""

import os

PARTS = [
    "H0-4: Google Maps 'plumber [your city]', pick 40 firms rated 4.5+ with "
    "100+ reviews and no booking button; pain: one missed 9pm burst-pipe "
    "call is a $400 job gone to a rival. ",
    "H4-8: AI builds each a one-page emergency booking demo with their "
    "name, logo, phone; the form pings the owner's phone via a free "
    "Telegram bot in 10 seconds. ",
    "Script (website contact form): 'Hi [Name], called after hours, got "
    "voicemail. I made you a booking page that pings your phone on every "
    "emergency request: [link]. $250 flat by Zelle, paid only after it is "
    "live and you test it yourself.' ",
    "H8-60: send 40, follow up non-replies at H36: 'Still want the demo "
    "link? It takes 2 minutes to test.' Expect 6 replies, 2 closes; "
    "install is adding the link to their Google profile and site, no "
    "passwords, 2 hours each. ",
    "2 x $250 = $500 by H72 via instant, fee-free Zelle. One close only "
    "by H48: offer repliers $199 day-3 install plus a $150 Google-review "
    "reply setup. $0 upfront: free Maps, free hosting, free Telegram bot.",
]


def main() -> None:
    text = "".join(PARTS)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

