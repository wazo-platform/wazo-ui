# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

from hamcrest import assert_that, greater_than, has_entries, has_length
from selenium.webdriver.common.by import By

from .helpers.base import IntegrationTest
from .helpers.pages.schedule import SchedulePage


class TestScheduleForm(IntegrationTest):
    asset = 'base'

    def setUp(self):
        self.page = SchedulePage(self.browser.driver).go(1)

    def test_add_delete_add_row(self):
        page = self.page
        page.open_tab('exceptional_periods')

        page.add_exceptional_period()
        page.delete_exceptional_period(page.exceptional_period_rows()[0])
        page.add_exceptional_period()

        rows = page.exceptional_period_rows()
        assert_that(rows, has_length(1))
        row = rows[0]
        selects = page.driver.execute_script(
            '''
            var selects = $(arguments[0]).find('select.selectfield');
            return {
              total: selects.length,
              without_select2: selects.not('.select2-hidden-accessible').length,
            };
            ''',
            row,
        )
        assert_that(selects, has_entries(total=greater_than(0), without_select2=0))
        submitted = page.driver.execute_script(
            r'''
            return $('#exceptional_periods').closest('form').serializeArray()
              .map(function (field) { return field.name; })
              .filter(function (name) {
                return /^exceptional_periods-\d+-hours_start$/.test(name);
              });
            '''
        )
        assert_that(submitted, has_length(1))

        page.wait_submit_disabled(True)
        for name in ('hours_start', 'hours_end'):
            row.find_element(By.CSS_SELECTOR, f'input[name$="{name}"]').send_keys(
                '08:00'
            )
        for name in ('week_days', 'month_days', 'months'):
            page.select_all(f'exceptional_periods-1-{name}')
        page.driver.execute_script(
            "$('#exceptional_periods').closest('form').validator('validate');"
        )
        page.wait_submit_disabled(False)

    def test_destination_type_shows_its_fields(self):
        page = self.page
        command = page.driver.find_element(By.NAME, 'closed_destination-custom-command')
        page.wait_submit_disabled(False)

        page.select(By.ID, 'closed_destination-type', 'Custom')

        page.wait().until(lambda driver: command.is_displayed())
        page.wait_submit_disabled(True)
        command.send_keys('Hangup()')
        page.wait_submit_disabled(False)
