"""Unit tests for reCAPTCHA frame matching (v2 + Enterprise)."""

from wafer.browser._recaptcha import _is_recaptcha_frame


class TestIsRecaptchaFrame:
    def test_v2_anchor(self):
        url = "https://www.google.com/recaptcha/api2/anchor?ar=1&k=KEY"
        assert _is_recaptcha_frame(url, "anchor")

    def test_v2_bframe(self):
        url = "https://www.google.com/recaptcha/api2/bframe?hl=en&k=KEY"
        assert _is_recaptcha_frame(url, "bframe")

    def test_enterprise_anchor(self):
        # AliExpress / Alibaba x5sec punish pages embed reCAPTCHA Enterprise.
        url = "https://www.google.com/recaptcha/enterprise/anchor?ar=1&k=KEY&co=..."
        assert _is_recaptcha_frame(url, "anchor")

    def test_enterprise_bframe(self):
        url = "https://www.google.com/recaptcha/enterprise/bframe?hl=en&k=KEY"
        assert _is_recaptcha_frame(url, "bframe")

    def test_wrong_kind_does_not_match(self):
        url = "https://www.google.com/recaptcha/enterprise/anchor?k=KEY"
        assert not _is_recaptcha_frame(url, "bframe")

    def test_non_recaptcha_frame(self):
        assert not _is_recaptcha_frame("https://example.com/iframe.html", "anchor")
        assert not _is_recaptcha_frame("", "anchor")
