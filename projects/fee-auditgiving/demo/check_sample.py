"""Show audit outcomes from a synthetic policy and three payout rows."""

POLICY_ID = "P-01"
POLICY_MONTH = "2026-02"
UNIT_AMOUNT = 30_000

PAYOUTS = (
    ("A-001", "2026-02", 30_000, "정산!F7"),
    ("A-002", "2026-02", 25_000, "정산!F8"),
    ("A-003", None, 30_000, "정산!F9"),
)


def main():
    for case_id, received_month, paid, cell in PAYOUTS:
        evidence = f"{POLICY_ID} · {cell}"
        if received_month is None:
            print(f"{case_id}  확인 필요   {evidence} · 접수월을 확인하세요.")
            continue
        if received_month != POLICY_MONTH:
            print(f"{case_id}  적용 제외   {evidence} · 정책 적용 기간 밖입니다.")
            continue

        difference = paid - UNIT_AMOUNT
        status = "위반 후보" if difference else "정상     "
        print(
            f"{case_id}  {status}   {evidence} · 예상 {UNIT_AMOUNT:,}원"
            f" · 실제 {paid:,}원 · 차액 {difference:,}원"
        )


if __name__ == "__main__":
    main()
