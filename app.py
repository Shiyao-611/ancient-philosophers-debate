# import streamlit as st
# from agents import agents  # 导入 agents.py 中的哲学家列表
# from dotenv import load_dotenv
# import os
# from PIL import Image

# # Load environment variables
# load_dotenv()
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# # Page setup
# st.set_page_config(page_title="Ancient Debate Arena", layout="wide")
# st.title("🎭 Talking to the Dead Minds! Ancient Philosophers")
# st.write(
#     "Customize philosophers, eras, and watch them debate any topic with avatars and chat bubbles. "
#     "You can also join the debate!"
# )

# # -----------------------
# # Sidebar: Choose agents
# # -----------------------
# st.sidebar.header("🧙 Select Your Philosophers")

# # 选择参与哲学家数量
# num_agents = st.sidebar.slider("Number of debaters", 1, len(agents), 3)

# # 多选选择具体哲学家
# selected_names = st.sidebar.multiselect(
#     "Choose philosophers for the debate",
#     options=[a.name for a in agents],
#     default=[a.name for a in agents[:num_agents]]
# )

# # 根据选择生成实际参与辩论的 agents 列表
# debate_agents = [a for a in agents if a.name in selected_names]

# # -----------------------
# # Debate Setup
# # -----------------------
# topic = st.text_input("Debate Topic", "What is the meaning of virtue?")
# rounds = st.slider("Number of debate rounds", 1, 6, 3)
# start = st.button("Start Debate")

# # -----------------------
# # Chat Bubble Function
# # -----------------------
# def render_chat_bubble(name, era, avatar_path, text, align="left"):
#     """Create messenger-style chat bubble using st.image + st.markdown"""
#     img = Image.open(avatar_path)

#     if align == "left":
#         col1, col2 = st.columns([1, 5])
#         with col1:
#             st.image(img, width=60)
#         with col2:
#             st.markdown(
#                 f"""
#             <div style='background: #f1f0f0; padding: 10px 15px; border-radius: 12px;'>
#                 <b>{name}</b> <span style='color: #888;'>({era})</span><br>
#                 {text}
#             </div>
#             """,
#                 unsafe_allow_html=True,
#             )
#     else:
#         col1, col2 = st.columns([5, 1])
#         with col1:
#             st.markdown(
#                 f"""
#             <div style='background: #d0e8ff; padding: 10px 15px; border-radius: 12px; text-align: right;'>
#                 <b>{name}</b> <span style='color: #555;'>({era})</span><br>
#                 {text}
#             </div>
#             """,
#                 unsafe_allow_html=True,
#             )
#         with col2:
#             st.image(img, width=60)

# # -----------------------
# # Initialize session state
# # -----------------------
# if "history" not in st.session_state:
#     st.session_state.history = ""

# if "human_inputs" not in st.session_state:
#     st.session_state.human_inputs = {}

# if "join_status" not in st.session_state:
#     st.session_state.join_status = {}

# if "debate_rounds" not in st.session_state:
#     st.session_state.debate_rounds = 0

# if "debate_started" not in st.session_state:
#     st.session_state.debate_started = False

# # 重置状态的函数
# def reset_debate():
#     st.session_state.history = ""
#     st.session_state.human_inputs = {}
#     st.session_state.join_status = {}
#     st.session_state.debate_rounds = 0
#     st.session_state.debate_started = True

# # -----------------------
# # Debate Execution
# # -----------------------
# if start:
#     reset_debate()

# if st.session_state.debate_started and len(debate_agents) > 0:
#     st.subheader("📜 Debate Transcript")
    
#     # 显示当前辩论状态
#     current_round = len([k for k in st.session_state.human_inputs.keys() 
#                         if st.session_state.human_inputs[k]]) + 1
    
#     # 循环执行每一轮辩论
#     for r in range(current_round):
#         if r >= rounds:
#             break
            
#         st.markdown(f"## 🔥 Round {r+1}")
#         st.write("---")
        
#         # 哲学家发言
#         for idx, agent in enumerate(debate_agents):
#             reply = agent.generate_response(topic, st.session_state.history)
#             side = "left" if idx % 2 == 0 else "right"
#             render_chat_bubble(agent.name, agent.era, agent.avatar_path, reply, align=side)
#             st.session_state.history += f"{agent.name} ({agent.era}): {reply}\n"
        
#         # 人类参与部分
#         st.markdown("---")
        
#         # 使用唯一的键来存储每轮的加入状态
#         join_key = f"join_{r}"
#         if join_key not in st.session_state.join_status:
#             st.session_state.join_status[join_key] = False
        
#         # 切换加入状态的按钮
#         if st.button(f"{'✓ Joined' if st.session_state.join_status[join_key] else 'Join Round ' + str(r+1) + ' as Human'}", 
#                     key=f"join_btn_{r}"):
#             st.session_state.join_status[join_key] = not st.session_state.join_status[join_key]
#             st.rerun()
        
#         # 如果用户选择加入这一轮
#         if st.session_state.join_status[join_key]:
#             # 获取或初始化人类输入
#             input_key = f"human_input_{r}"
#             if input_key not in st.session_state.human_inputs:
#                 st.session_state.human_inputs[input_key] = ""
            
#             # 文本输入框
#             human_reply = st.text_area(
#                 f"Your response for Round {r+1}",
#                 value=st.session_state.human_inputs[input_key],
#                 key=f"user_input_{r}",
#                 height=100
#             )
            
#             # 提交按钮
#             if st.button("Submit Response", key=f"submit_{r}"):
#                 if human_reply.strip():
#                     st.session_state.human_inputs[input_key] = human_reply
#                     st.session_state.history += f"Human: {human_reply}\n"
#                     render_chat_bubble("You", "Present", "assets/human.png", human_reply, align="left")
#                     st.success(f"Response submitted for Round {r+1}!")
#                     st.rerun()
#                 else:
#                     st.warning("Please enter a response before submitting.")
            
#             # 如果已经提交了响应，显示它
#             elif st.session_state.human_inputs[input_key]:
#                 st.info(f"You already submitted a response for this round. Click 'Edit Response' to modify.")
#                 if st.button("Edit Response", key=f"edit_{r}"):
#                     st.session_state.human_inputs[input_key] = ""
#                     st.rerun()

#     # 添加一个结束辩论的按钮
#     if current_round >= rounds:
#         st.success("🎉 Debate Completed!")
#         if st.button("Start New Debate"):
#             reset_debate()
#             st.rerun()
# else:
#     st.info("👈 Select philosophers and click 'Start Debate' to begin!")

import streamlit as st
from agents import agents  # 导入 agents.py 中的哲学家列表
from dotenv import load_dotenv
import os
from PIL import Image

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Page setup
st.set_page_config(page_title="Ancient Debate Arena", layout="wide")
st.title("🎭 Talking to the Dead Minds! Ancient Philosophers")
st.write(
    "Customize philosophers, eras, and watch them debate any topic with avatars and chat bubbles. "
    "You can also join the debate!"
)

# -----------------------
# Sidebar: Choose agents
# -----------------------
st.sidebar.header("🧙 Select Your Philosophers")

# 选择参与哲学家数量
num_agents = st.sidebar.slider("Number of debaters", 1, len(agents), 3)

# 多选选择具体哲学家
selected_names = st.sidebar.multiselect(
    "Choose philosophers for the debate",
    options=[a.name for a in agents],
    default=[a.name for a in agents[:num_agents]]
)

# 根据选择生成实际参与辩论的 agents 列表
debate_agents = [a for a in agents if a.name in selected_names]

# -----------------------
# Debate Setup
# -----------------------
topic = st.text_input("Debate Topic", "What is the meaning of virtue?")
rounds = st.slider("Number of debate rounds", 1, 6, 3)
start = st.button("Start Debate")

# -----------------------
# Chat Bubble Function
# -----------------------
def render_chat_bubble(name, era, avatar_path, text, align="left"):
    """Create messenger-style chat bubble using st.image + st.markdown"""
    try:
        # 尝试加载头像，如果失败则使用占位符
        img = Image.open(avatar_path) if avatar_path and os.path.exists(avatar_path) else None
    except Exception as e:
        img = None
    
    if align == "left":
        col1, col2 = st.columns([1, 5])
        with col1:
            if img:
                st.image(img, width=60)
            else:
                # 显示一个简单的占位符
                st.markdown(f"<div style='width: 60px; height: 60px; background-color: #ddd; border-radius: 50%; display: flex; align-items: center; justify-content: center;'><b>{name[0] if name else '?'}</b></div>", unsafe_allow_html=True)
        with col2:
            st.markdown(
                f"""
            <div style='background: #f1f0f0; padding: 10px 15px; border-radius: 12px; margin-bottom: 10px;'>
                <b>{name}</b> <span style='color: #888;'>({era})</span><br>
                {text}
            </div>
            """,
                unsafe_allow_html=True,
            )
    else:
        col1, col2 = st.columns([5, 1])
        with col1:
            st.markdown(
                f"""
            <div style='background: #d0e8ff; padding: 10px 15px; border-radius: 12px; text-align: right; margin-bottom: 10px;'>
                <b>{name}</b> <span style='color: #555;'>({era})</span><br>
                {text}
            </div>
            """,
                unsafe_allow_html=True,
            )
        with col2:
            if img:
                st.image(img, width=60)
            else:
                # 显示一个简单的占位符
                st.markdown(f"<div style='width: 60px; height: 60px; background-color: #ddd; border-radius: 50%; display: flex; align-items: center; justify-content: center;'><b>{name[0] if name else '?'}</b></div>", unsafe_allow_html=True)

# -----------------------
# Initialize session state
# -----------------------
if "history" not in st.session_state:
    st.session_state.history = ""

if "human_inputs" not in st.session_state:
    st.session_state.human_inputs = {}

if "join_status" not in st.session_state:
    st.session_state.join_status = {}

if "debate_started" not in st.session_state:
    st.session_state.debate_started = False

if "displayed_human_responses" not in st.session_state:
    st.session_state.displayed_human_responses = {}

if "current_round" not in st.session_state:
    st.session_state.current_round = 0

if "agent_speeches" not in st.session_state:
    st.session_state.agent_speeches = {}

# 重置状态的函数
def reset_debate():
    st.session_state.history = ""
    st.session_state.human_inputs = {}
    st.session_state.join_status = {}
    st.session_state.debate_started = True
    st.session_state.displayed_human_responses = {}
    st.session_state.current_round = 0
    st.session_state.agent_speeches = {}

# 继续到下一轮的函数
def next_round():
    st.session_state.current_round += 1

# 提交人类响应的函数
def submit_human_response(round_num, response):
    st.session_state.human_inputs[round_num] = response
    st.session_state.history += f"Human (Round {round_num+1}): {response}\n"
    st.session_state.displayed_human_responses[round_num] = response
    st.rerun()

# -----------------------
# Debate Execution
# -----------------------
if start:
    reset_debate()
    st.rerun()

if st.session_state.debate_started and len(debate_agents) > 0:
    st.subheader("📜 Debate Transcript")
    
    current_round = st.session_state.current_round
    
    # 显示当前轮次状态
    st.info(f"**Current Round:** {current_round + 1} of {rounds}")
    
    # 显示所有已完成的轮次
    for r in range(current_round + 1):
        if r >= rounds:
            break
            
        st.markdown(f"## 🔥 Round {r+1}")
        st.write("---")
        
        # 生成并显示这一轮的哲学家发言
        for idx, agent in enumerate(debate_agents):
            # 生成发言的唯一键
            speech_key = f"round_{r}_agent_{agent.name}"
            
            # 如果还没有生成发言，则生成
            if speech_key not in st.session_state.agent_speeches:
                reply = agent.generate_response(topic, st.session_state.history)
                st.session_state.agent_speeches[speech_key] = reply
                # 更新历史
                st.session_state.history += f"{agent.name} ({agent.era}): {reply}\n"
            
            # 显示发言
            reply = st.session_state.agent_speeches[speech_key]
            side = "left" if idx % 2 == 0 else "right"
            render_chat_bubble(agent.name, agent.era, agent.avatar_path, reply, align=side)
        
        # 显示人类在这一轮的响应（如果已提交）
        if r in st.session_state.displayed_human_responses:
            st.write("---")
            human_response = st.session_state.displayed_human_responses[r]
            render_chat_bubble("You", "Present", "assets/human.png", human_response, align="left")
        
        # 人类参与部分（只显示在当前轮次）
        if r == current_round and r not in st.session_state.displayed_human_responses:
            st.write("---")
            st.markdown("### 👤 Your Turn")
            
            # 检查用户是否选择加入这一轮
            join_key = f"join_{r}"
            if join_key not in st.session_state.join_status:
                st.session_state.join_status[join_key] = True  # 默认加入当前轮
                
            # 如果用户选择加入这一轮，显示输入框
            if st.session_state.join_status[join_key]:
                # 显示当前已有的历史作为参考
                with st.expander("📝 View Debate History So Far"):
                    st.text(st.session_state.history)
                
                # 人类输入区域
                human_reply = st.text_area(
                    f"Your response for Round {r+1}",
                    value=st.session_state.human_inputs.get(f"input_{r}", ""),
                    key=f"user_input_{r}",
                    height=120,
                    placeholder="Type your response here... Keep it concise like the philosophers!"
                )
                
                # 提交按钮
                col1, col2, col3 = st.columns([1, 1, 3])
                with col1:
                    submit_clicked = st.button("Submit Response", key=f"submit_{r}")
                    if submit_clicked:
                        if human_reply.strip():
                            submit_human_response(r, human_reply)
                        else:
                            st.warning("Please enter a response before submitting.")
                with col2:
                    if st.button("Skip Round", key=f"skip_{r}"):
                        # 跳过这一轮，不提交响应
                        st.session_state.displayed_human_responses[r] = None  # 标记为跳过
                        next_round()
                        st.rerun()
                with col3:
                    st.write("")  # 占位符
            else:
                # 用户选择不加入，提供加入选项
                if st.button("Join This Round", key=f"join_btn_{r}"):
                    st.session_state.join_status[join_key] = True
                    st.rerun()
        
        st.write("---")  # 分隔每轮辩论
    
    # 检查当前轮次是否已完成
    current_round_completed = (
        current_round in st.session_state.displayed_human_responses or
        current_round >= rounds
    )
    
    # 如果当前轮次已完成，显示继续按钮
    if current_round_completed and current_round < rounds - 1:
        st.write("---")
        if st.button(f"Continue to Round {current_round + 2}", key="continue_btn"):
            next_round()
            st.rerun()
    
    # 如果所有轮次都已完成，显示结束信息
    elif current_round >= rounds - 1 and current_round in st.session_state.displayed_human_responses:
        st.success("🎉 Debate Completed!")
        
        # 显示总结
        st.markdown("### 📊 Debate Summary")
        st.write(f"**Topic:** {topic}")
        st.write(f"**Rounds:** {rounds}")
        st.write(f"**Participants:** {', '.join([a.name for a in debate_agents])}")
        
        if st.button("Start New Debate", key="new_debate_btn"):
            # 重置状态
            reset_debate()
            st.session_state.debate_started = False
            st.rerun()
    
    # 如果还有轮次但用户跳过了，自动继续
    elif current_round < rounds - 1 and current_round not in st.session_state.displayed_human_responses:
        # 自动继续到下一轮（当用户跳过了当前轮）
        st.rerun()
        
else:
    st.info("👈 Select philosophers and click 'Start Debate' to begin!")

# 添加一个重置按钮到侧边栏
if st.session_state.debate_started:
    with st.sidebar:
        st.write("---")
        if st.button("Reset Debate", type="primary"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()