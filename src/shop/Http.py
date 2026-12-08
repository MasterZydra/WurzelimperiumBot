#!/usr/bin/env python
# -*- coding: utf-8 -*-

from src.core.HTTPCommunication import HTTPConnection
from src.core.HttpError import HTTPContentError
from src.shop.ShopError import ShopError, FullInventoryError, InsufficientFundsError
from src.logger.Logger import Logger
from urllib.parse import urlencode

class Http:
    __ERROR_MAPPING = {
        FullInventoryError:     {'Lager'},
        InsufficientFundsError: {'Geld'}
    }
    def __init__(self):
        self.__http: HTTPConnection = HTTPConnection()

    def buy(self, shop: int, productId: int, amount: int = 1) -> bool:
        parameter = urlencode({
            's': shop,
            'page': 1,
            'change_page_only': 0,
            'produkt[0]': productId,
            'anzahl[0]': amount
        })
        try:
            header = {'Content-Type': 'application/x-www-form-urlencoded'}
            response, content = self.__http.send(f'stadt/shop.php?s={shop}', 'POST', parameter, header)
            self.__http.check_http_state_ok(response)
            self.__http.check_http_content_for_errormessage(content)
            return True
        except HTTPContentError as e:
            self.__convert_http_content_error_to_shop_error(e)

    def buy_aqua(self, productId: int, amount: int = 1) -> bool:
        adresse = f'ajax/ajax.php?products={productId}:{amount}&do=shopBuyProducts&type=aqua&token={self.__http.token()}'
        try:
            response, content = self.__http.send(adresse)
            self.__http.check_http_state_ok(response)
            self.__http.check_http_content_for_errormessage(content)
        except HTTPContentError as e:
            self.__convert_http_content_error_to_shop_error(e)

    def __convert_http_content_error_to_shop_error(self, error: HTTPContentError):
        error_message: str = str(error)
        for error_type, keywords in self.__ERROR_MAPPING.items():
            if any(keyword in error_message for keyword in keywords):
                raise error_type(error_message) from error
        raise ShopError(f'Unknown ingame error message on purchase: {error_message}.') from error