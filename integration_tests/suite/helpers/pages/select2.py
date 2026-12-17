# Copyright 2018-2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

# Based from https://gist.github.com/rafaelugolini/d2067a8c8c54026ac029

from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    WebDriverException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class Select2:
    TIMEOUT = 4

    def __init__(self, element, root):
        self.browser = root
        self.element = self.browser.find_element(
            By.ID,
            f'select2-{element.get_attribute("id")}-container',
        )

    def click(self, element=None):
        if element is None:
            element = self.element
        element.click()

    def open(self):
        if not self.is_open:
            self.click()
            WebDriverWait(self.browser, self.TIMEOUT).until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, 'span.select2-dropdown')
                )
            )

    def close(self):
        if self.is_open:
            self.click()

    def select(self, name):
        # Select2 can redraw its results after opening: find the item again
        def click_item(_):
            for item in self.items:
                if item.text == name:
                    self.click(item)
                    return True
            return False

        WebDriverWait(
            self.browser,
            self.TIMEOUT,
            ignored_exceptions=[StaleElementReferenceException],
        ).until(click_item, f'Select2 item not found: {name}')

    def ajax_complete(self, driver):
        try:
            return driver.execute_script('return jQuery.active == 0')
        except WebDriverException:
            return False

    @property
    def is_open(self):
        try:
            self.dropdown
        except NoSuchElementException:
            return False
        return True

    @property
    def dropdown(self):
        return self.browser.find_element(By.CSS_SELECTOR, 'span.select2-dropdown')

    @property
    def items(self):
        self.open()
        WebDriverWait(self.browser, self.TIMEOUT).until(
            self.ajax_complete, 'Timeout waiting for page to load'
        )
        return self.dropdown.find_elements(
            By.CSS_SELECTOR,
            'ul.select2-results__options li.select2-results__option',
        )
