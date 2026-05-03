# -*- coding: utf-8 -*-
import unittest
from http.client import responses

from laba_3 import app


class TestDateEvents(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_1(self):
        response = self.app.post('/', data={'num_1': '01.01'})
        text = response.data.decode('utf-8')
        self.assertIn('Новый год', text)

    def test_2(self):
        response = self.app.post('/', data={'num_1': '23.02'})
        text = response.data.decode('utf-8')
        self.assertIn('День защитника Отечества', text)

    def test_3(self):
        response = self.app.post('/', data={'num_1': '08.03'})
        text = response.data.decode('utf-8')
        self.assertIn('Международный женский день', text)

    def test_4(self):
        response = self.app.post('/', data={'num_1': '09.05'})
        text = response.data.decode('utf-8')
        self.assertIn('День Победы', text)

    def test_5(self):
        response = self.app.post('/', data={'num_1': '12.06'})
        text = response.data.decode('utf-8')
        self.assertIn('День России', text)

    def test_6(self):
        response = self.app.post('/', data={'num_1': '99.99'})
        text = response.data.decode('utf-8')
        self.assertIn('событие не найдено', text)

    def test_7(self):
        response = self.app.post('/', data={'num_1': '30.02'})
        text = response.data.decode('utf-8')
        self.assertIn('событие не найдено', text)

    def test_8(self):
        response = self.app.post('/', data={'num_1': '01-01'})
        text = response.data.decode('utf-8')
        self.assertIn('Неверный формат', text)

    def test_9(self):
        response = self.app.post('/', data={'num_1': '01/01'})
        text = response.data.decode('utf-8')
        self.assertIn('Неверный формат', text)

    def test_10(self):
        response = self.app.post('/', data={'num_1': 'первое января'})
        text = response.data.decode('utf-8')
        self.assertIn('Неверный формат', text)

    def test_11(self):
        response = self.app.post('/', data={'num_1': ''})
        text = response.data.decode('utf-8')
        self.assertIn('Вы ничего не ввели', text)

    def test_12(self):
        response = self.app.post('/', data={'num_1': '9.5'})
        text = response.data.decode('utf-8')
        self.assertIn('День Победы', text)

    def test_13(self):
        response = self.app.post('/', data={'num_1': '.'})
        text = response.data.decode('utf-8')
        self.assertIn('неполную дату', text)

    def test_14(self):
        response = self.app.post('/', data={'num_1': '03.08'})
        text = response.data.decode('utf-8')
        self.assertIn('перепутали день и месяц', text)

if __name__ == '__main__':
    unittest.main()