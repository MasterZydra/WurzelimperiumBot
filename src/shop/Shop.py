#!/usr/bin/env python
# -*- coding: utf-8 -*-

from src.logger.Logger import Logger
from src.shop.Http import Http
from src.shop.ShopProducts import ShopProducts
from src.shop.ShopError import FullInventoryError, InsufficientFundsError
from src.stock.Stock import Stock
from src.product.ProductData import ProductData

class Shop:
    _instance = None

    def __new__(self):
        if self._instance is None:
            self._instance = super(Shop, self).__new__(self)
            self._instance.__initClass()
        return self._instance
    
    def __initClass(self):
        self.__http = Http()

    def buy(self, product_name: str | int, amount: int) -> bool:
        """
        Buy products from NPC Shop.

        Args:
            product_name (str | int):   The product to buy. Pass the product name as string or the product ID as int.
            amount (int):               The amount of the respective product to buy.

        Returns:
            bool    True if the purchase process and following stock update were successful, False otherwise.
        """
        if type(product_name) is int:
            product_name = ProductData().get_product_by_id(product_name).get_name()

        product = ProductData().get_product_by_name(product_name)
        if product is None:
            Logger().print_error(f'Product "{product_name}" not found')
            return False

        productId = product.get_id()

        shop = None
        for k, id in ShopProducts.products().items():
            if product_name in k:
                shop = id
                break
        try:
            if shop in [1,2,3,4]:
                self.__http.buy(shop, productId, amount)
            elif shop == 0:
                self.__http.buy_aqua(productId, amount)
            else:
                Logger().print_error(f'Product "{product_name}" not found in NPC shops')
                return False
        except FullInventoryError as e:
            Logger().print_exception(f'Failed to buy product {productId} {amount} times: {str(e)}')
            return False
            # Add here what should happen if the purchase failed due to full inventory.
        except InsufficientFundsError as e:
            Logger().print_exception(f'Failed to buy product {productId} {amount} times: {str(e)}')
            return False
            # Add here what should happen if the purchase failed due to having not enough money.
        except Exception as e:
            Logger().print_exception(f'Failed to buy product {productId} {amount} times: {str(e)}')
            # Standard exception block moved from shop/Http.py
            return False

        return Stock().update()
