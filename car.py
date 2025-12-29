from abc import ABC, abstractmethod

class Car(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

class Tesla(Car):
    def start_engine(self):
        print("By using voice control.")

    def stop_engine(self):
        print("By using manual breals and automatic breaks.")

class BMW(Car):
    def start_engine(self):
        print("By using key.")

    def stop_engine(self):
        print("By using manual breaks.")

class Main:
    @staticmethod
    def main():
        tesla = Tesla()
        bmw = BMW()

        tesla.start_engine()
        tesla.stop_engine()

        bmw.start_engine()
        bmw.stop_engine()

Main.main()