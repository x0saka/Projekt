from abc import ABC, abstractmethod

class Auto(ABC):

    def __init__(self, rendszam, tipus, ar):
        self._rendszam = rendszam
        self._tipus = tipus
        self._ar = ar

    def get_rendszam(self):
        return self._rendszam

    def get_ar(self):
        return self._ar

    @abstractmethod
    def info(self):
        pass