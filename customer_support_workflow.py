import os
from autogen import ConversableAgent,AssistantAgent, UserProxyAgent
from dotenv import load_dotenv

load_dotenv()

model="gpt-4"
llm_config={
    "model":model,
    "api_key":os.environ.get("OPENAI_API_KEY"),
}

inquiry_agent = ConversableAgent(
    name="Inquiry_Agent",
    llm_config=llm_config,
    system_message= "You handle customer queries and classify them",
)

response_agent = ConversableAgent(
    name="Response_Agent",
    llm_config=llm_config,
    system_message= "You provide automate responses based on the inquiry classification",
)

knowledge_base_agent = ConversableAgent(
    name="Knowledge_Base_Agent",
    llm_config=llm_config,
    system_message= "You search the company's knowldge base for solutions to customer issues",
)
troubleshooting_agent = ConversableAgent(
    name="Troubleshooting_Agent",
    llm_config=llm_config,
    system_message= "You guide customers through troublshotting steps to resolve thier issues.",
)

feedback_agent = ConversableAgent(
    name="Feedback_Agent",
    llm_config=llm_config,
    system_message= "You collect customer feedback on the reslution process.",
)

escalation_agent = ConversableAgent(
    name="Escalation_Agent",
    llm_config=llm_config,
    system_message= "You identify cases that require human intervention.",
)

human_support_agent = ConversableAgent(
    name="Human_Support_Agent",
    llm_config=llm_config,
    system_message= "You connect customers with human support representatives.",
)

user_proxy  = UserProxyAgent(
    name = "User",
    human_input_mode = "NEVER",
    is_termination_msg =lambda x: x.get("content", "").find("TERMINATE")!=-1,
    code_execution_config = {
        "last_n_messages": 1,
        "work_dir": "my_code",
        "use_docker": False,
    }
)

user_proxy.register_nested_chats(
    [
        {
            "recipient":response_agent,
            "message": lambda recipient,messages, sender, config : f"Classify and respond to this inquiry: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },

        {
            "recipient":knowledge_base_agent,
            "message": lambda recipient,messages, sender, config : f"Search for solutios to this: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },
        {
            "recipient":troubleshooting_agent,
            "message": lambda recipient,messages, sender, config : f"troubleshoot this problem: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },
          {
            "recipient":feedback_agent,
            "message": lambda recipient,messages, sender, config : f"provide feedback to the solution provided: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },
            {
            "recipient":escalation_agent,
            "message": lambda recipient,messages, sender, config : f"escalate this issue to the human: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },
       
    ],
     trigger=inquiry_agent,

)

initial_inquiry = (
    """My internet is not working, and I have already tried rebooting the router."""
)

user_proxy.initiate_chat(
    recipient=inquiry_agent,
    message=initial_inquiry,
    max_turns=2,
    summary_method ="last_msg"
)









