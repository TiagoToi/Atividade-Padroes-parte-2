
"""
patterns_demo.py
Demonstração de 4 padrões:
 - Singleton (Config)
 - Factory Method (NotificationFactory)
 - Strategy (Priority strategies)
 - Observer (Publisher/Subscriber notificando criação de tasks)
"""
from abc import ABC, abstractmethod
from typing import List

# -------------------------
# Singleton: Config / Logger
# -------------------------
class SingletonMeta(type):
    _instances = {}
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Config(metaclass=SingletonMeta):
    def __init__(self):
        self.app_name = "TaskManager"
        self.debug = True

class Logger(metaclass=SingletonMeta):
    def log(self, msg: str):
        cfg = Config()
        prefix = f"[{cfg.app_name}]"
        print(prefix, msg)

# -------------------------
# Factory Method: Notifications
# -------------------------
class Notification(ABC):
    @abstractmethod
    def send(self, message: str):
        pass

class EmailNotification(Notification):
    def send(self, message: str):
        Logger().log(f"Email sent: {message}")

class SMSNotification(Notification):
    def send(self, message: str):
        Logger().log(f"SMS sent: {message}")

class PushNotification(Notification):
    def send(self, message: str):
        Logger().log(f"Push sent: {message}")

class NotificationFactory:
    @staticmethod
    def create(channel: str) -> Notification:
        channel = channel.lower()
        if channel == "email":
            return EmailNotification()
        elif channel == "sms":
            return SMSNotification()
        elif channel == "push":
            return PushNotification()
        else:
            raise ValueError("Unknown channel")

# -------------------------
# Strategy: Priority calculation
# -------------------------
class PriorityStrategy(ABC):
    @abstractmethod
    def compute(self, task) -> int:
        pass

class SimplePriorityStrategy(PriorityStrategy):
    def compute(self, task) -> int:
        # priority based only on importance (1-5)
        return task.importance

class DeadlineAwareStrategy(PriorityStrategy):
    def compute(self, task) -> int:
        # higher priority if near deadline; simple heuristic
        days = task.deadline_days
        if days <= 1:
            bonus = 5
        elif days <= 3:
            bonus = 3
        else:
            bonus = 0
        return task.importance + bonus

# -------------------------
# Observer: Publisher/Subscriber
# -------------------------
class Subscriber(ABC):
    @abstractmethod
    def update(self, event: str, payload: dict):
        pass

class EmailSubscriber(Subscriber):
    def __init__(self, address):
        self.address = address
    def update(self, event: str, payload: dict):
        NotificationFactory.create("email").send(f"[{event}] {payload}")

class SMSSubscriber(Subscriber):
    def __init__(self, number):
        self.number = number
    def update(self, event: str, payload: dict):
        NotificationFactory.create("sms").send(f"[{event}] {payload}")

class Publisher:
    def __init__(self):
        self._subs: List[Subscriber] = []
    def subscribe(self, sub: Subscriber):
        self._subs.append(sub)
    def unsubscribe(self, sub: Subscriber):
        self._subs.remove(sub)
    def notify(self, event: str, payload: dict):
        for s in list(self._subs):
            s.update(event, payload)

# -------------------------
# Domain: Task
# -------------------------
class Task:
    def __init__(self, title: str, importance: int = 1, deadline_days: int = 7):
        self.title = title
        self.importance = importance  # 1-5
        self.deadline_days = deadline_days
        self.priority = None

    def __repr__(self):
        return f"Task(title={self.title!r}, importance={self.importance}, deadline_days={self.deadline_days}, priority={self.priority})"

# -------------------------
# Application: TaskManager
# -------------------------
class TaskManager:
    def __init__(self, strategy: PriorityStrategy, publisher: Publisher):
        self.strategy = strategy
        self.publisher = publisher
        self.tasks: List[Task] = []

    def add_task(self, task: Task):
        # compute priority using Strategy pattern
        task.priority = self.strategy.compute(task)
        self.tasks.append(task)
        # notify observers about new task
        self.publisher.notify("task_created", {"title": task.title, "priority": task.priority})

    def list_tasks(self):
        return sorted(self.tasks, key=lambda t: t.priority, reverse=True)

# -------------------------
# Demo
# -------------------------
def demo():
    cfg = Config()
    cfg.app_name = "TREE-DESK Patterns Demo"
    Logger().log("Demo iniciado")

    pub = Publisher()
    pub.subscribe(EmailSubscriber("user@example.com"))
    pub.subscribe(SMSSubscriber("+5511999999999"))

    # choose strategy (Strategy pattern)
    strategy = DeadlineAwareStrategy()
    manager = TaskManager(strategy, pub)

    # create tasks
    t1 = Task("Corrigir bug login", importance=5, deadline_days=1)
    t2 = Task("Refatorar módulo X", importance=3, deadline_days=10)
    t3 = Task("Escrever documentação", importance=2, deadline_days=2)

    manager.add_task(t1)
    manager.add_task(t2)
    manager.add_task(t3)

    Logger().log("Tarefas ordenadas por prioridade:")
    for t in manager.list_tasks():
        Logger().log(repr(t))

if __name__ == "__main__":
    demo()
