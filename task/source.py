from task.node import Node

class Source:
    """
    Source lookup org mode files in order
    to provide a way to search for todos

    dir_path (str): represent the base search path for org files
    """

    dir_path: str

    def __init__(self, dir_path: str) -> None:
        self.dir_path = dir_path
    
    def load(self) -> Node:
        ...
