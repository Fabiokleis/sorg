from task.node import Node
from task.source import Source

def test_node_instance():
    n = Node(id='task1', parent_id=None)

    assert n.id == 'task1'

def test_node_parent_id():
    parent = Node(id='parent1', parent_id=None)
    n = Node(id='task1', parent_id=parent.id)

    assert n.parent_id == parent.id

def test_source_instance():
    s = Source(dir_path='~/org-files/')

    assert s.dir_path == '~/org-files/'

def test_source_load(mocker):
    s = Source(dir_path='~/org-files/')
    mocker.patch.object(s, 'load', return_value=Node(id='task1', parent_id=None))
    
    n = s.load()

    assert n.id == 'task1'
    s.load.assert_called_once()
