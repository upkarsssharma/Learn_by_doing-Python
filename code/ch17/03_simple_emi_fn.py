def monthly_emi(principal, annual_rate, months):
    r = annual_rate / (12 * 100)
    if r == 0:
        return principal / months
    num = principal * r * ((1 + r) ** months)
    den = ((1 + r) ** months) - 1
    return round(num / den, 2)

print("EMI 1L @ 12%:", monthly_emi(100_000, 12, 12))
print("EMI 0% promo:", monthly_emi(12_000, 0, 12))
