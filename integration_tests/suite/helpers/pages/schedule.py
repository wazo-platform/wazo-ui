# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from .page import Page


class SchedulePage(Page):
    def go(self, schedule_id):
        self.driver.get(self.build_url('schedules', str(schedule_id)))
        self.wait_for(By.ID, 'exceptional_periods')
        return self

    def open_tab(self, tab_id):
        self.driver.find_element(By.CSS_SELECTOR, f'a[href="#{tab_id}"]').click()
        self.wait_visible(By.ID, tab_id)

    def exceptional_period_rows(self):
        return self.driver.find_elements(
            By.CSS_SELECTOR,
            '#exceptional_periods .dynamic-table tr:not(.row-template)',
        )

    def add_exceptional_period(self):
        self.driver.find_element(
            By.CSS_SELECTOR, '#exceptional_periods .add-row-entry'
        ).click()

    def delete_exceptional_period(self, row):
        row.find_element(By.CLASS_NAME, 'delete-row-entry').click()

    def select_all(self, select_id):
        self.driver.find_element(
            By.CSS_SELECTOR, f'#{select_id} + .select2-container .select2-selection'
        ).click()
        self.wait_visible(By.CSS_SELECTOR, 'span.select2-dropdown')
        self.driver.find_element(
            By.XPATH,
            '//span[contains(@class, "select2-dropdown")]'
            '//button[contains(., "Select All") and not(contains(., "Unselect"))]',
        ).click()

    def submit_disabled(self):
        return self.driver.execute_script(
            "return $('#exceptional_periods').closest('form')"
            ".find('[type=submit]').first().hasClass('disabled');"
        )

    def wait_submit_disabled(self, disabled):
        try:
            self.wait().until(lambda _: self.submit_disabled() == disabled)
        except TimeoutException:
            invalid = self.driver.execute_script(
                "return $('#exceptional_periods').closest('form')"
                ".find($.fn.validator.Constructor.INPUT_SELECTOR)"
                ".filter(function () { return this.validity && !this.validity.valid; })"
                ".map(function () { return this.name; }).get();"
            )
            raise AssertionError(
                f'submit button disabled should be {disabled}; invalid fields: {invalid}'
            )
