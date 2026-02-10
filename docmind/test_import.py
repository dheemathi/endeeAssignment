try:
    from langchain.agents import create_react_agent
    print("Found in langchain.agents")
except ImportError:
    pass

try:
    from langchain.agents.react.agent import create_react_agent
    print("Found in langchain.agents.react.agent")
except ImportError:
    pass

try:
    from langchain_community.agents import create_react_agent
    print("Found in langchain_community.agents")
except ImportError:
    pass
