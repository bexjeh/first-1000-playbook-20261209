import os

TEXT = (
    "Day 1: your agent lists 150 local clinics, salons and tradesmen with no online booking, "
    "then scores the 40 whose pages show missed calls and slow replies. It drafts each a 3-line audit "
    "and builds one demo: an AI receptionist that answers FAQs, books appointments and texts back missed "
    "calls, on free tiers. Days 2-4: send all 40 audits; expect 12 replies, 5 calls, and 2 yeses at $525 "
    "for setup plus the first month. Days 5-7: the agent builds both receptionists, the owner tests each, "
    "and you collect 50% upfront and 50% on go-live. If a client stalls, the agent chases the reply and rebooks the call the same day, so no lead dies quietly. Cost to start: $0, no ads, no audience. Maths: 2 x $525 = $1,050, minus "
    "about 3% card fees ($31) = $1,019 in your account by day 7. Start today: pick one trade, list 20 "
    "businesses, and send the first audit before lunch."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
