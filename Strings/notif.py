from abc import ABC, abstractmethod


# Abstract Base Class (Abstraction)
class Notification(ABC):

    def __init__(self, recipient: str):
        self.recipient = recipient

    @abstractmethod
    def send(self, message: str) -> None:
        """Each notification type must implement its own sending logic."""
        pass


# Child Class 1 (Inheritance + Polymorphism)
class EmailNotification(Notification):

    def send(self, message: str) -> None:
        print(f"Sending Email to {self.recipient}: {message}")


# Child Class 2 (Inheritance + Polymorphism)
class SMSNotification(Notification):

    def send(self, message: str) -> None:
        print(f"Sending SMS to {self.recipient}: {message}")


# Child Class 3 (Inheritance + Polymorphism)
class PushNotification(Notification):

    def send(self, message: str) -> None:
        print(f"Sending Push Alert to {self.recipient}: {message}")


# Polymorphic execution: One interface, multiple behaviors
def notify_user(channel: Notification, text: str) -> None:
    # We call .send() without worrying whether it's an email, SMS, or push alert
    channel.send(text)


# Usage
channels = [
    EmailNotification("userexample.com"),
    SMSNotification("+1234567890"),
    PushNotification("Device_Token_99A"),
]

for channel in channels:
    notify_user(channel, "Your order has shipped!")