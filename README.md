# 🚀 使用 LangChain 和 FastAPI 构建的 RAG 系统 🌐

欢迎来到这个仓库！本项目展示了如何使用 **LangChain** 和 **FastAPI** 构建一个强大的 RAG（检索增强生成）系统，通过将外部数据集成到生成过程中来生成上下文相关且准确的响应。

## 📋 项目概述

RAG 系统结合了检索和生成功能，提供更智能的 AI 驱动响应。本项目使用 **LangChain** 处理文档和嵌入，使用 **FastAPI** 部署快速、可扩展的 API，包括：

- 🗂️ **文档加载**：从各种来源加载数据（文本、PDF 等）。
- ✂️ **文本分割**：将大型文档分割成可管理的块。
- 🧠 **嵌入**：生成向量嵌入以实现高效的搜索和检索。
- 🔍 **向量存储**：将嵌入存储在向量存储中以实现快速的相似性搜索。
- 🔧 **检索**：根据用户查询检索最相关的文档块。
- 💬 **生成响应**：使用检索到的数据与语言模型（LLM）生成准确、上下文感知的答案。
- 🌐 **FastAPI**：将 RAG 系统部署为可扩展的 API，便于交互。

## ⚙️ 设置和安装

### 前提条件

确保您已安装以下内容：
- 🐍 Python 3.10+
- 🐳 Docker（可选，用于部署）
- 🛠️ PostgreSQL 或 FAISS（用于向量存储）

### 安装步骤

1. **设置虚拟环境**：
   ```bash
   python -m venv venv
   source venv/bin/activate   # 适用于 Linux/Mac
   venv\Scripts\activate      # 适用于 Windows
   ```

2. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

3. **运行企业知识库系统**：
   ```bash
   python main_corporate.py
   ```

   现在，您的 FastAPI 应用将在 `http://127.0.0.1:8000` 上运行 🎉！

### 添加您的 Qwen API 密钥 🔑

要将 Qwen 语言模型集成到您的 RAG 系统中，您需要提供 Qwen API 密钥。请按照以下步骤进行设置：

1. 获取 API 密钥：如果您还没有 API 密钥，可以通过登录阿里云 DashScope 平台的账户来生成您的 Qwen API 密钥。

2. 创建 .env 文件：在项目根目录中创建一个 .env 文件，以安全地存储您的 API 密钥。.env 文件允许您加载环境变量。

3. 将 API 密钥添加到 .env 文件中：打开 .env 文件并添加以下行，将 your-qwen-api-key 替换为您的实际 Qwen 密钥：

```bash
QWEN_API_KEY=your-qwen-api-key
```

4. 在代码中加载 API 密钥：确保您的应用在运行时加载此密钥。在 Python 代码中，您可以使用 python-dotenv 包自动从 .env 文件加载环境变量：

```bash
pip install python-dotenv
```

然后，在您初始化 Qwen API 的地方添加：

```python
from dotenv import load_dotenv
import os

load_dotenv()

qwen_api_key = os.getenv("QWEN_API_KEY")
```

现在，您的 Qwen API 密钥已从环境安全加载，您可以开始在 RAG 系统中使用它了！🎉

## 🛠️ 功能特性

- **检索增强生成**：结合两者的优势——检索相关数据并生成有洞察力的响应。
- **可扩展的 API**：FastAPI 使得部署和扩展 RAG 系统变得容易。
- **文档处理**：支持多种文档类型进行加载和处理。
- **向量嵌入**：使用 FAISS 或其他向量存储实现高效搜索。

## 🛡️ 安全性

- 🔐 **OAuth2 和 API 密钥** 认证支持，确保安全的 API 访问。
- 🔒 **TLS/SSL** 用于传输中的数据加密。
- 🛡️ **数据加密** 用于敏感文档存储。

## 🚀 部署

### Docker 部署
如果您想使用 Docker 部署 RAG 系统，只需构建 Docker 镜像并运行容器：

```bash
docker build -t rag-system .
docker run -p 8000:8000 rag-system
```

### 云部署
使用 **AWS**、**Azure** 或 **Google Cloud** 等平台将您的 RAG 系统部署到云端，设置简单。

## 🧠 未来增强功能

- 🔄 **实时数据集成**：添加实时数据源以实现动态响应。
- 🤖 **高级检索技术**：实施基于深度学习的检索器以实现更好的查询理解。
- 📊 **监控工具**：添加使用 Prometheus 或 Grafana 等工具的监控，以获得性能洞察。

## 🤝 贡献

想要贡献？欢迎 fork 这个仓库，提交 pull request，或打开 issue。我们欢迎所有贡献！🛠️

## 📄 许可证

本项目采用 MIT 许可证授权。

---

🎉 **感谢您查看使用 LangChain 和 FastAPI 的 RAG 系统！** 如果您有任何问题或建议，请随时联系或打开 issue。让我们一起构建一些惊人的东西！