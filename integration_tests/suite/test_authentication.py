# Copyright 2018-2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

import base64

from hamcrest import (
    assert_that,
    calling,
    contains_string,
    equal_to,
    has_entries,
    has_item,
    not_,
    raises,
)
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from wazo_test_helpers.auth import AuthClient

from .helpers.base import IntegrationTest
from .helpers.constants import USERNAME_PASSWORD_ERROR


class TestLogin(IntegrationTest):
    asset = 'base'

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.auth = AuthClient('127.0.0.1', cls.service_port(9497, 'auth'))

    def setUp(self):
        self.browser.logout()

    def test_empty_login(self):
        login = self.browser.login
        login.fill_name('username', '')
        login.fill_name('password', '')

        submit = login.driver.find_element(By.ID, 'submit')
        assert_that(submit.get_attribute('class'), contains_string('disabled'))

        login.save(waiting=False)

        username = login.get_input_name('username')
        assert_that(username.has_error_class())

        password = login.get_input_name('password')
        assert_that(password.has_error_class())

    def test_invalid_login(self):
        login = self.browser.login
        login.fill_name('username', 'test')
        login.fill_name('password', 'foobar')

        submit = login.driver.find_element(By.ID, 'submit')
        assert_that(submit.get_attribute('class'), not_(contains_string('disabled')))

        login.save(waiting=False)

        username = login.get_input_name('username')
        assert_that(username.get_error().text, equal_to(USERNAME_PASSWORD_ERROR))

        password = login.get_input_name('password')
        assert_that(password.get_error().text, equal_to(USERNAME_PASSWORD_ERROR))

    def test_submit_after_empty_submit(self):
        login = self.browser.login
        login.fill_name('username', '')
        login.fill_name('password', '')
        login.save(waiting=False)

        login.fill_name('username', 'test')
        login.fill_name('password', 'foobar')
        with self.auth.capture_requests() as capture:
            login.save(waiting=False)

        credentials = base64.b64encode(b'test:foobar').decode()
        assert_that(
            capture.requests,
            has_item(
                has_entries(
                    method='POST',
                    path='/0.1/token',
                    headers=has_entries(Authorization=f'Basic {credentials}'),
                )
            ),
        )

    def test_cannot_access_without_login(self):
        assert_that(
            calling(self.browser.__getattr__).with_args('index'),
            raises(TimeoutException),
        )
