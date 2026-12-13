from fractions import Fraction


class PenaltyCalculator:
    def __init__(self):
        # Constants for time conversion
        self.DAYS_PER_MONTH = 30
        self.MONTHS_PER_YEAR = 12
        self.DAYS_PER_YEAR = 360  # 12 months * 30 days

    def convert_days_to_months_days(self, total_days):
        """Convert total days to months and days"""
        months = total_days // self.DAYS_PER_MONTH
        remaining_days = total_days % self.DAYS_PER_MONTH
        return months, remaining_days

    def calculate_penalty(self, years, months, days, fine, ratio, is_reduction):
        """
        Calculate the new penalty based on the provided inputs
        """
        ratio_fraction = Fraction(str(ratio)).limit_denominator(1_000_000)
        factor = Fraction(1) - ratio_fraction if is_reduction else Fraction(1) + ratio_fraction

        # Yüksek gün değerlerini hesaplamadan önce 30 günlük aylara aktar.
        normalized_months = int(months) + (int(days) // self.DAYS_PER_MONTH)
        normalized_days = int(days) % self.DAYS_PER_MONTH

        if is_reduction and factor <= 0:
            final_years = 0
            final_months = 0
            final_days = 0
        else:
            # Eski CezaMatik bileşen sırası korunur: oran önce yıl ve
            # ay+gün bölümlerine uygulanır, ardından bileşenler eklenir
            # veya çıkarılır.
            adjusted_year_days = int(years) * self.DAYS_PER_YEAR * ratio_fraction
            adjusted_years = adjusted_year_days // self.DAYS_PER_YEAR
            remaining_year_days = adjusted_year_days % self.DAYS_PER_YEAR

            adjusted_month_day_days = (
                normalized_months * self.DAYS_PER_MONTH + normalized_days
            ) * ratio_fraction
            adjusted_months = adjusted_month_day_days // self.DAYS_PER_MONTH
            adjustment_days = (
                remaining_year_days
                + (adjusted_month_day_days % self.DAYS_PER_MONTH)
            )

            if is_reduction:
                final_years = int(years) - adjusted_years
                final_months = normalized_months - adjusted_months
                final_days = Fraction(normalized_days) - adjustment_days

                if final_days < 0:
                    missing_days = -final_days
                    divisor = self.DAYS_PER_MONTH * missing_days.denominator
                    borrow_months = (
                        missing_days.numerator + divisor - 1
                    ) // divisor
                    final_months -= borrow_months
                    final_days += borrow_months * self.DAYS_PER_MONTH

                if final_months < 0:
                    borrow_years = (
                        -final_months + self.MONTHS_PER_YEAR - 1
                    ) // self.MONTHS_PER_YEAR
                    final_years -= borrow_years
                    final_months += borrow_years * self.MONTHS_PER_YEAR

                final_years = max(0, final_years)
                final_months = max(0, final_months)
                final_days = max(Fraction(0), final_days)
            else:
                final_years = int(years) + adjusted_years
                final_months = normalized_months + adjusted_months
                final_days = Fraction(normalized_days) + adjustment_days

                extra_months = final_days // self.DAYS_PER_MONTH
                final_months += extra_months
                final_days %= self.DAYS_PER_MONTH

            final_days = final_days.numerator // final_days.denominator

        if fine > 0:
            scaled_fine = Fraction(int(fine)) * max(Fraction(0), factor)
            fine_result = scaled_fine.numerator // scaled_fine.denominator
            if is_reduction:
                fine_result = max(1, fine_result)
        else:
            fine_result = 0

        return {
            "years": int(final_years),
            "months": int(final_months),
            "days": int(final_days),
            "fine": int(fine_result)
        }

    def days_to_years_months_days(self, total_days):
        """
        Convert total days to years, months, and days
        """
        years = int(total_days) // self.DAYS_PER_YEAR
        remaining_days = int(total_days) % self.DAYS_PER_YEAR

        months = remaining_days // self.DAYS_PER_MONTH
        days = remaining_days % self.DAYS_PER_MONTH

        decimal_part = total_days - int(total_days)
        if decimal_part > 0:
            days += decimal_part

        return {
            "years": years,
            "months": months,
            "days": days
        }
