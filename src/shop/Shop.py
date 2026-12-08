#!/usr/bin/env python
# -*- coding: utf-8 -*-

from src.logger.Logger import Logger
from src.shop.Http import Http
from src.shop.ShopProducts import ShopProducts
from src.shop.ShopError import FullInventoryError, InsufficientFundsError
from src.stock.Stock import Stock
from src.product.Product import Product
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

    def buy(self, product: Product | str | int, amount: int) -> bool:
        """
        Buy products from NPC Shop.

        Args:
            product (Product | str | int):  The product to buy.
            amount (int):                   The amount of the respective product to buy.

        Returns:
            bool    True if the purchase process and following stock update were successful, False otherwise.
        """
        match product:
            case Product():
                product_item = product
            case int() | str() as p if str(p).isdigit():
                product_item = ProductData().get_product_by_id(int(product))
            case str():
                product_item = ProductData().get_product_by_name(product)
            case _:
                Logger().print_error(f'Wrong input for "{str(product)}"')
                return False

        if product_item is None:
            Logger().print_error(f'Product "{str(product)}" not found')
            return False

        product_name = product_item.get_name()
        shop = None
        for name, id in ShopProducts.products().items():
            if product_name in name:
                shop = id
                break
        try:
            product_id = product_item.get_id()
            if shop in [1,2,3,4]:
                self.__http.buy(shop, product_id, amount)
            elif shop == 0:
                self.__http.buy_aqua(product_id, amount)
            else:
                Logger().print_error(f'Product "{product_name}" not found in NPC shops')
                return False
        except FullInventoryError as e:
            Logger().print_error(f'Failed to buy product {product_name} {amount} times: {str(e)}')
            return False
            # Add here what should happen if the purchase failed due to full inventory.
        except InsufficientFundsError as e:
            Logger().print_error(f'Failed to buy product {product_name} {amount} times: {str(e)}')
            return False
            # Add here what should happen if the purchase failed due to having not enough money.
        except Exception as e:
            Logger().print_exception(f'Failed to buy product {product_name} {amount} times: {str(e)}')
            # Standard exception block moved from shop/Http.py
            return False

        Logger().print(f'Bought {product_name} {amount} times from NPC shop.')
        return Stock().update()
