from playwright.sync_api import expect
from pages.base_page import BasePage
from pytest_check import check

class ConstantCalculationPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.__toggle = page.locator("[data-test-id='toggleImg']")
        self.__constant_calculation_link = page.get_by_role("link", name="menuIcon Constants &")
        self.__attributes_list = page.locator("div.card-listing.overflow-y-auto.pb-4.px-4")
        self.__const_create_btn = page.locator("[data-test-id=\"primaryButton\"]")
        self.__const_value_field = page.locator("[data-test-id=\"value\"]")
        self.__description_field = page.locator("[data-test-id=\"description\"]")
        self.__save_btn = page.get_by_role("button", name="Save")
        self.__const_success_msg = page.get_by_text("Constant created")
        self.__cal_tab = page.get_by_role("tab", name="Calculations")
        self.__cal_create_btn = page.get_by_role("button", name="Create", exact=True)
        self.__cal_name = page.locator("[data-test-id=\"name\"]")
        self.__left_select = page.locator('[data-test-id="left-select"] div:has-text("Select")')
        self.__right_select = page.locator('[data-test-id="right-select"] div')
        self.__plus_btn = page.locator('[data-test-id="up-btn"]')
        self.__formula_rows = self.page.locator("div.flex.gap-2.my-3")
        self.__cal_success_msg = page.get_by_text("Calculation created")
        self.__const_search = page.locator("[data-test-id=\"searchBar\"]")
        self.__yes_btn = page.get_by_role("button", name="Yes")
        self.__const_update_msg = page.get_by_text("Constant updated")

    # each row is inside 'a'. Look for an <h1> nested anywhere inside 'a'. The dot (.) means inside this element.
    # "normalize-space(text()" ensure leading spaces,trailing spaces and multiple spaces are removed. Select the <a> element that contains an <h1> whose text is exactly "2"
    def get_searched_const_value_element(self, constant_value:str):
        return self.page.locator(f"xpath=//a[.//h1[normalize-space(text())='{constant_value}']]")

    def click_toggle(self):
        self._click(self.__toggle)

    def click_constant_calculation(self):
        self._click(self.__constant_calculation_link)

    def click_attribute_group(self, attribute_group: str):
        attribute_locator = self.__attributes_list.get_by_text(attribute_group, exact=True)
        #expect(attribute_locator).to_be_visible(timeout=10000)
        self._click(attribute_locator)

    def click_const_create_btn(self):
        self._click(self.__const_create_btn)

    def enter_const_value(self, constant_value: str):
        self._fill(self.__const_value_field, constant_value)

    def enter_const_description(self, constant_description: str):
        self._fill(self.__description_field, constant_description)

    def click_save_btn(self):
        self._click(self.__save_btn)

    def verify_const_success_msg(self):
        expect(self.__const_success_msg).to_have_text("Constant created")
        #check.equal(self._get_text(self.__const_success_msg), "Constant created")

    def click_cal_tab(self):
        self._click(self.__cal_tab)

    def click_cal_create_btn(self):
        self._click(self.__cal_create_btn)

    def enter_cal_name(self, calculation_name: str):
        self._fill(self.__cal_name, calculation_name)

    def enter_cal_description(self, calculation_description: str):
        self._fill(self.__description_field, calculation_description)

    def build_formula(self, formula_steps: list):
        for index, step in enumerate(formula_steps):
            rows = self.__formula_rows
            row_count = rows.count()

            current_row = rows.nth(row_count - 1)

            # ----- LEFT SELECT first drop down -----
            left_dropdown = current_row.locator('[data-test-id="left-select"]').get_by_text("Select")
            left_dropdown.click()

            left_opt = self.page.locator(f".ant-select-dropdown .ant-select-item[title='{step['left_type']}']").first
            expect(left_opt).to_be_visible()
            left_opt.click()

            # ----- RIGHT SELECT second drop down -----
            right_dropdown = current_row.locator('[data-test-id="right-select"] div') #click the right dropdown in the current row
            right_dropdown.click()

            dropdown_panel = self.page.locator(".ant-select-dropdown:visible") #locate the currently visible dropdown panel and ensure panel is visible
            expect(dropdown_panel).to_be_visible(timeout=5000)

            # Scroll container used by AntD virtual list for large dropdowns
            scroll_container = dropdown_panel.locator(".rc-virtual-list-holder")
            desired_option = dropdown_panel.locator(f".ant-select-item[title='{step['left_value']}']") #Finds the option with the exact left_value in the dropdown

            # Scroll until option appears
            for _ in range(60):
                if desired_option.count() > 0:
                    break
                scroll_container.evaluate("el => el.scrollBy(0, 250)")
                self.page.wait_for_timeout(100)

            # Ensure item exists now
            expect(desired_option.first).to_be_visible(timeout=5000)

            # Bring into view and click
            desired_option.first.scroll_into_view_if_needed()
            desired_option.first.click()

            # ----- CLICK + BUTTON to add new row-----
            if index != len(formula_steps) - 1:
                plus_btn = current_row.locator('[data-test-id="up-btn"]').first
                expect(plus_btn).to_be_visible()
                plus_btn.click()

            # small delay
            self.page.wait_for_timeout(300)

    def verify_cal_success_msg(self):
        expect(self.__cal_success_msg).to_have_text("Calculation created")
        #check.equal(self._get_text(self.__cal_success_msg), "Calculation created")

    def click_const_search(self):
        self._click(self.__const_search)

    def enter_const_value_search(self, constant_search_term:str):
        self._fill(self.__const_search,constant_search_term)

    def click_searched_const(self, constant_value):
        expect(self.get_searched_const_value_element(constant_value)).to_be_visible()
        self.get_searched_const_value_element(constant_value).click()

    def enter_new_const_description(self, edit_constant_description:str):
        self._fill(self.__description_field, edit_constant_description)

    def click_yes_btn(self):
        self._click(self.__yes_btn)

    def verify_const_update_msg(self):
        expect(self.__const_update_msg).to_have_text("Constant updated")