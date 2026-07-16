class Node:
    """
    node is a helpful todo representation

    id (str): must be unique id of task
    parent_id (str): subtask relation 
    """
    id: str
    parent_id: str | None

    def __init__(self, id: str, parent_id: str | None) -> None:
        self.id = id
        self.parent_id = parent_id
        
    def __str__(self) -> str:
        return f'node_id: {self.id} parent_id: {self.parent_id}'
