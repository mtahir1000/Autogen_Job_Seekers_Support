import os
from autogen import ConversableAgent,AssistantAgent, UserProxyAgent
from dotenv import load_dotenv

load_dotenv()

model="gpt-3.5-turbo"
llm_config={
    "model":model,
    "api_key":os.environ.get("OPENAI_API_KEY"),
}

criteria_agent = AssistantAgent(
    name="CriteriaFetchAgent",
    llm_config=llm_config,
    system_message= (
    "Scrape Urban Food Alliance internship page and extract:"
    "-required skills/areas (e.g software, data, community engagement),"
    "-hours/week, remote/in-perosn expectations,"
    "-application guidance (resume, cover letter,)"
    ),
)

job_search_agent = AssistantAgent(
    name="JobSearchAgent",
    llm_config=llm_config,
    system_message= "Using the extracted UFA criteria, find matching UFA interhisp roles"
    " or simialr NGO roles that align."
)

resume_agent = AssistantAgent(
    name="ResumeAgent",
    llm_config=llm_config,
    system_message= "You create tailored resumes using users profile and UFA criteria",
)

gap_analysis_agent = AssistantAgent(
    name="GapAnalysisAgent",
    llm_config=llm_config,
    system_message= "You analyse qualifications and suggest improvements for target jobs",
)

outreach_agent = AssistantAgent(
    name="OutreachAgent",
    llm_config=llm_config,
    system_message= "Draft a cover letter/email that aligns with UFAs mission.",
)


user_proxy  = UserProxyAgent(
    name = "UserProxy",
    human_input_mode = "TERMINATE",
    #is_termination_msg =lambda x: x.get("content", "").find("TERMINATE")!=-1,
    system_message="You represent the job seeker ; provide your profile to start",
    code_execution_config = False
)

user_proxy.register_nested_chats(
    [
           {
            "recipient":criteria_agent,
            "message": lambda recipient,messages, sender, config : f"Classify and find the suitable jobs: {messages[-1]['content']}",
            "summary_method":"last_msg",
            "max_turns":1,
        },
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

initial_job_inquiry= (
    """Here are my details:
    - Experience : 5 Years in 
    - Skills : Python, Dhango, REST APIs, AWS
    - Desired Role : Backend Developer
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









