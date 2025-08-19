import os
from autogen import ConversableAgent,AssistantAgent, UserProxyAgent
from dotenv import load_dotenv

load_dotenv()

model="gpt-3.5-turbo"
llm_config={
    "model":model,
    "api_key":os.environ.get("OPENAI_API_KEY"),
}

job_search_agent = ConversableAgent(
    name="JobSearchAgent",
    llm_config=llm_config,
    system_message= "You help find suitable jobs based on qualification and experience",
)

resume_agent = ConversableAgent(
    name="ResumeAgent",
    llm_config=llm_config,
    system_message= "You create tailored resumes for specific jobs",
)

gap_analysis_agent = ConversableAgent(
    name="GapAnalysisAgent",
    llm_config=llm_config,
    system_message= "You analyse qualifications and suggest improvements for target jobs",
)

outreach_agent = ConversableAgent(
    name="OutreachAgent",
    llm_config=llm_config,
    system_message= "You write peronalised outreach messages for job applications.",
)

human_support_agent = ConversableAgent(
    name="HumanSupportAgent",
    llm_config=llm_config,
    system_message= "You connect job seekers with human support representatives.",
)

user_proxy  = UserProxyAgent(
    name = "User",
    human_input_mode = "NEVER",
    is_termination_msg =lambda x: x.get("content", "").find("TERMINATE")!=-1,
    system_message="You represent the job seeker and initiate the job search process",
    code_execution_config = {
        "last_n_messages": 1,
        "work_dir": "my_code",
        "use_docker": False,
    }
)

user_proxy.register_nested_chats(
    [
        {
            "recipient":job_search_agent,
            "message": lambda recipient,messages, sender, config : f"Classify and find the suitable jobs: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },

        {
            "recipient":resume_agent,
            "message": lambda recipient,messages, sender, config : f"Tailor the resume for this job: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },
        {
            "recipient":gap_analysis_agent,
            "message": lambda recipient,messages, sender, config : f"Analyse qualification and suggest improvements for this job: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },

          {
            "recipient":outreach_agent,
            "message": lambda recipient,messages, sender, config : f"Write personalized outreach message: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },
                  
    ],
     trigger=job_search_agent,

)

# initial_job_inquiry= (
#     """Here are my details:
#     - Experience : 5 Years in software engineering
#     - Skills : Python, Dhango, REST APIs, AWS
#     - Desired Role : Backend Developer
#     - Location : Remote or SF
#     Please help me find suitable jobs and prepare tailored applicatiobs.
#     """
# )

initial_job_inquiry= (
    """Here are my details:
    - Experience : 5 Years in financial industry
    - Skills : Financial Reporting, GAAP, IFRS, Budegting, Accounting, Financial Analysis, QuickBooks
    - Desired Role : Financial Analyst
    - Location : Remote or SF
    Please help me find suitable jobs and prepare tailored applicatiobs.
    """
)

user_proxy.initiate_chat(
    recipient=job_search_agent,
    message=initial_job_inquiry,
    max_turns=2,
    summary_method ="last_msg"
)









