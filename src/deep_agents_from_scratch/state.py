"""TODO 추적과 가상 파일 시스템을 포함한 딥 에이전트 상태 관리 모듈입니다.

이 모듈은 다음 기능을 지원하는 확장된 에이전트 상태 구조를 정의합니다:
- TODO 리스트를 통한 작업 계획 및 진행 상황 추적
- 상태에 저장된 가상 파일 시스템을 통한 컨텍스트 오프로딩
- reducer 함수를 활용한 효율적인 상태 병합
"""

from typing import Annotated, Literal, NotRequired 
from typing_extensions import TypedDict 
from langchain.agents import AgentState 

class Todo(TypedDict):
    """복잡한 워크플로에서 진행 상황을 추적하기 위한 구조화된 작업 항목입니다.

    속성: 
        content: 작업에 대한 짦고 구체적인 설명
        status: 현재 상태 - pending, in_progress, 또는 completed 
    """

    content: str 
    status: Literal["pending", "in_progress", "completed"]

def file_reducer(left, right):
    """두 개의 파일 딕셔너리를 병합하며, 오른쪽 딕셔너리가 우선권을 가집니다.
    
    에이전트 상태의 files 필드에 대한 reducer 함수로 사용되며,
    가상 파일 시스템을 점진적으로 업데이트할 수 있도록 합니다.

    Arg:
        left: 왼쪽 딕셔너리(기존 파일들)
        right: 오른쪽 딕셔너리(새로 추가되거나 업데이트된 파일들)

    Return: 
        오른쪽 값이 왼쪽 값을 덮어쓴 병합된 딕셔너리
    """

    if left is None: 
        return right 
    elif right is None:
        return left 
    else:
        return {**left, **right}
    
class DeepAgentState(AgentState):
    """작업 추적과 가상 파일 시스템을 포함하는 확장된 에이전트 상태입니다.

    LangGraph의 AgentState를 상속하며, 다음 항목을 추가합니다:
    - todos: 작업 계획 및 진행 상항 추적을 위한 Todo 항목 목록 
    - files: 파일명을 키로 하고 내용을 값으로 하는 딕셔너리 형태의 가상 파일 시스템
    """
    todos: NotRequired[list[Todo]]
    files: Annotated[NotRequired[dict[str,str]], file_reducer]