from abc import ABC, abstractmethod


class MentionHandler(ABC):
    @abstractmethod
    def handle_mention(self) -> bool:
        """요청을 끝까지 처리했으면 True. 사용법만 안내했거나 실패했으면 False."""

    @abstractmethod
    def can_handle(self):
        pass
