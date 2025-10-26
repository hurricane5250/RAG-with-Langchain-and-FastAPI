# RAG系统核心模块
# 
# 本模块实现了基于LangChain和阿里云百炼的检索增强生成(RAG)系统
# 主要功能：
# 1. 文档加载和预处理
# 2. 文本向量化和索引构建  
# 3. 相似度检索
# 4. 基于检索结果的智能问答
#
# 技术栈：
# - LangChain: RAG流程编排框架
# - 阿里云通义千问: 大语言模型
# - DashScope Embeddings: 文本嵌入模型
# - FAISS: 向量相似度搜索引擎
# - FastAPI: Web服务框架
#
# 作者: RAG-with-Langchain-and-FastAPI项目
# 创建时间: 2024年

from dotenv import load_dotenv
import os

from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Tongyi
from langchain_community.embeddings import DashScopeEmbeddings

# 加载环境变量配置文件
load_dotenv()
# 获取阿里云百炼的API密钥，用于调用通义千问模型和DashScope嵌入服务
alibaba_api_key = os.getenv("ALIBABA_API_KEY")

# 初始化大语言模型（LLM）- 使用阿里云百炼的通义千问模型
# qwen-turbo是通义千问的高性能版本，适合问答任务
llm = Tongyi(dashscope_api_key=alibaba_api_key, model="qwen-turbo")

# 初始化文本嵌入模型 - 使用阿里云百炼的DashScope Embeddings
# text-embedding-v2是阿里云最新的文本嵌入模型，能够将文本转换为向量表示
embeddings = DashScopeEmbeddings(dashscope_api_key=alibaba_api_key, model="text-embedding-v2")

# 设置RAG（检索增强生成）系统的函数
def setup_rag_system():
    """
    初始化RAG系统的核心组件，包括文档加载、文本分割、向量化和检索器设置
    
    返回:
        retriever: 配置好的文档检索器，用于根据查询找到相关文档片段
    """
    # 加载文档数据 - 从指定路径加载文本文件
    # 这里加载的是关于北极熊的科普文档
    loader = TextLoader('data/my_document.txt')
    documents = loader.load()

    # 文本分割 - 将长文档分割成合适大小的文本块
    # chunk_size=500: 每个文本块约500个字符，适合大多数LLM的上下文窗口
    # chunk_overlap=50: 文本块之间有50字符重叠，确保语义连贯性
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    document_chunks = splitter.split_documents(documents)

    # 创建FAISS向量存储 - 将文本块转换为向量并建立索引
    # FAISS (Facebook AI Similarity Search) 是高效的相似度搜索库
    # 这里使用DashScope嵌入模型将文本转换为向量表示
    vector_store = FAISS.from_documents(document_chunks, embeddings)

    # 配置文档检索器 - 设置检索参数
    # search_type="similarity": 使用余弦相似度进行检索
    # search_kwargs={"k": 5}: 返回最相关的5个文档片段
    # 其他可选参数: "mmr" (最大边际相关性) 或 "similarity_score_threshold" (相似度阈值)
    retriever = vector_store.as_retriever(
        search_type="similarity",  # 或 "mmr" 或 "similarity_score_threshold"
        search_kwargs={"k": 5}  # 可以根据需要调整返回结果的数量
    )
    return retriever

# 从RAG系统获取回答的函数
def get_rag_response(query: str):
    """
    根据用户查询从RAG系统生成智能回答
    
    参数:
        query (str): 用户输入的问题或查询
        
    返回:
        dict: 包含生成答案的LLMResult对象，包含回答文本、使用的token数等信息
    """
    # 初始化RAG检索系统
    retriever = setup_rag_system()

    # 执行文档检索 - 根据查询找到最相关的文档片段
    # invoke方法会返回与查询最相似的k个文档块（前面设置为5个）
    retrieved_docs = retriever.invoke(query)

    # 构建上下文 - 将检索到的文档片段合并为单个字符串
    # 每个文档片段之间用换行符分隔，保持内容清晰分离
    context = "\n".join([doc.page_content for doc in retrieved_docs])

    # 构建提示词 - 将检索到的上下文与用户查询结合
    # 使用明确的指令格式，指导LLM基于提供的上下文回答问题
    # 注意：LLM.generate()方法期望接收字符串列表作为输入
    prompt = [f"基于以下信息回答问题：\n\n{context}\n\n问题：{query}"]

    # 调用大语言模型生成最终回答
    # llm.generate()会返回LLMResult对象，包含生成的文本和元数据
    generated_response = llm.generate(prompt)
    
    return generated_response













