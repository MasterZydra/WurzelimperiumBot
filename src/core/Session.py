#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
Created on 21.01.2017

@author: MrFlamez
'''

from src.logger.Logger import Logger
import time, i18n

i18n.load_path.append('lang')

class Session:
    """Session represents a PHP session"""
    # Session is valid for 2 h (7200 s)
    __lifetime: float         = 7200.00
    # Reserve time is used to complete all actions in before the end of the session
    __lifetime_reserve: float =  300.00

    def __init__(self):
        """Initialization of all attributes with a default value"""
        self.__session_id: str | None = None
        self.__server_url: str | None = None
        self.__server: str | None = None
        self.__start_time: float | None = None
        self.__end_time: float | None = None

    def __is_expired(self) -> bool:
        """Check if open session is elapsed"""
        if self.__end_time is None:
            return True
        return time.time() > self.__end_time

    def is_valid(self) -> bool:
        """Check is the current session is valid"""
        # TODO: Check where this function can be used
        return self.__session_id is not None and not self.__is_expired()

    def open(self, session_id, server, server_url) -> None:
        """Open a new session"""
        self.__session_id = session_id
        self.__server = server
        self.__server_url = server_url

        self.__start_time = time.time()
        self.__end_time = self.__start_time + (self.__lifetime - self.__lifetime_reserve)
        Logger().debug(f'Session (ID: {str(self.__session_id)}) started')

    def close(self) -> None:
        """Reset all informations"""
        session_id = str(self.__session_id)
        self.__session_id = None
        self.__server_url = None
        self.__server = None
        self.__start_time = None
        self.__end_time = None
        Logger().debug(f'Session (ID: {session_id}) closed')

    def get_remaining_time(self) -> float:
        """Get remaining time unit the session expires"""
        if self.__end_time is None:
            return 0.00
        return max(0.00, self.__end_time - time.time())

    def get_session_id(self) -> str | None:
        """Get session id"""
        return self.__session_id

    def get_server(self) -> str | None:
        """Get server number"""
        return self.__server

    def get_server_url(self) -> str | None:
        """Get server URL"""
        return self.__server_url
