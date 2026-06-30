from playwright.sync_api import expect


class MenuPage:
    def __init__(self, page):
        self.page = page

    @property
    def menu_button(self):
        return self.page.locator("#react-burger-menu-btn")

    @property
    def all_items_link(self):
        return self.page.get_by_text("All Items")

    @property
    def about_link(self):
        return self.page.get_by_text("About")

    @property
    def logout_link(self):
        return self.page.get_by_text("Logout")

    @property
    def reset_app_state_link(self):
        return self.page.get_by_text("Reset App State")

    @property
    def logout_sidebar_link(self):
        return self.page.locator("#logout_sidebar_link")

    def logout(self):
        self.menu_button.click()
        expect(self.all_items_link).to_be_visible()
        expect(self.about_link).to_be_visible()
        expect(self.logout_link).to_be_visible()
        expect(self.reset_app_state_link).to_be_visible()
        self.logout_sidebar_link.click()

    def click_app_reset_button(self):
        expect(self.reset_app_state_link).to_be_visible()
        self.reset_app_state_link.click()
