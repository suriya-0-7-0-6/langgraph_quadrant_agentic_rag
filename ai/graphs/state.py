from typing import TypedDict, Annotated,List, Optional, Dict, Any, Union, Tuple
from pydantic import BaseModel, Field
import operator


import operator

def latest(_, new):
    return new

def merge_dict(a, b):
    return {**a, **b}

def unique_ordered(a, b):
    seen = set(a)
    return a + [x for x in b if x not in seen]


class AgentState(TypedDict):
    query: str
    rewritten_query: Annotated[str, latest] 
    on_topic: bool
    subqueries: Annotated[list[str], latest]
    retrieved_docs: Annotated[list[str], operator.add]

class SubqueryState(TypedDict):
    subquery: str
    metadata_filters: Annotated[Dict[str, Any], latest]
    retrieved_docs: Annotated[list[str], operator.add]