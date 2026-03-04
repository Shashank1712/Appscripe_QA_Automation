from pages.base_page import BasePage


class SignupPage(BasePage):

    def click_signup(self):

        # wait until homepage loads
        self.page.wait_for_load_state("networkidle")

        # click the real signup button (new UI text)
        self.page.get_by_text("Get Free", exact=False).first.click()