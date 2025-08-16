from abc import ABC, abstractmethod

class Notification(ABC):
    
    @abstractmethod
    def send_notification(self, text):
        pass

class EmailNotification(Notification):

    def send_notification(self, text):
        if text == "":
            print("provide valid text")
            return False
        print("text has been sent vai an Email")
        return True
    
        