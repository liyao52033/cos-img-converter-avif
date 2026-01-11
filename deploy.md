## 一、先纠正一个核心误区（非常关键）

> **MCP 并不是“远程跑 GitHub 仓库代码”**

无论是：

- MCP
- uv
- PyPI
- ModelScope MCP

**都不支持“直接远程执行 GitHub 仓库里的 Python 文件”**。

👉 **必须先安装成 Python 包（wheel / sdist），再本地运行**

你看到的“直接用 GitHub”的情况，本质只有两种：

1. **PyPI 包**（GitHub 只是源码地址）
2. **ModelScope 做了镜像 + 自动构建**

------

## 二、为什么 MCP 的 `command / args` 不能写 GitHub 地址？

你的 MCP 配置本质是：

```
{
  "command": "uv",
  "args": ["run", "main.py"]
}
```

这一步等价于在本机执行：

```
uv run main.py
```

⚠️ MCP **只会调用你本地的命令行**，它：

- ❌ 不 clone 仓库
- ❌ 不拉 GitHub
- ❌ 不远程执行代码

所以：

> **args 永远只能是“本地可执行的东西”**

------

## 三、正确的 MCP 发布路线（标准答案）

> **GitHub → PyPI → uv → MCP**

## 四、包的正确结构（重点）

假设仓库叫：

```
cos-img-converter-avif
```

### 正确目录结构（一定要这样）

```
cos-img-converter-avif/
├── pyproject.toml
├── README.md
└── src/
    └── cos_img_converter_avif/
        ├── __init__.py
        ├── main.py
        ├── _utils.py
```

### ⚠️ 关键点

1. **包名 ≠ 仓库名**
2. **只能用小写 + 下划线**
3. `src/` 模式是必须的（uv / PyPI 最稳）

------

## 五、为什么你 `from ._utils import *` 还报错？

说明 **包根本没被当成包安装**

常见原因只有 3 个：

### 1️⃣ 缺少 `__init__.py`

```
cos_img_converter_avif/
└── __init__.py  ❗ 必须存在
```

### 2️⃣ `pyproject.toml` 没声明包路径

必须有：

```
[tool.setuptools.packages.find]
where = ["src"]
```

或者（推荐）：

```
[tool.setuptools]
package-dir = {"" = "src"}
```

### 3️⃣ 你是直接 `python main.py` 跑的

❌ 这样相对导入一定炸
 ✅ 必须通过 **模块入口**

------

## 六、正确的 `pyproject.toml`

```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "cos-img-converter-avif"
version = "0.1.0"
description = "COS image converter MCP tool"
readme = "README.md"
requires-python = ">=3.13"
dependencies = []

[project.scripts]
cos-img-converter-avif = "cos_img_converter_avif.main:main"

[tool.setuptools]
package-dir = {"" = "src"}

[tool.setuptools.packages.find]
where = ["src"]
```

------

## 七、本地验证（一定要做）

### 本地直接跑（最基础）

```sh
uv tool run .
```

如果这一步不报错，说明：

- 项目结构 OK
- `pyproject.toml` 能解析
- entry-point 能加载

### 模拟“已安装状态”

```sh
uv tool run --from . cos-img-converter-avif
```

这一步的意义是：

- uv 把当前目录当成“安装源”
- 再用 **包名** 启动 tool
- 完全等价于「发布到 PyPI 之后的使用方式」

### 清理缓存

```sh
uv cache clean
```

### 发布后使用

```sh
uv tool run cos-img-converter-avif
```

如果这一步不通：

> ❌ 不要发布
>  ❌ MCP 也一定跑不起来

------

## 八、发布到 PyPI

### 1️⃣ 注册 PyPI 账号

https://pypi.org

### 2️⃣ 安装发布工具

在项目目录下执行：

```
uv venv
```

这会在当前目录创建一个虚拟环境。创建完成后，再安装包：

```
uv pip install twine
```

### 3️⃣ 构建包

1. **确保安装了 build**

```
python -m pip install --upgrade build
```

1. **构建你的项目**
    在项目根目录（有 `pyproject.toml` 或 `setup.py` 的地方）运行：

```
python -m build .
```

或者指定输出目录：

```
python -m build --wheel --sdist --outdir dist
```

生成：

```html
dist/
├── cos_img_converter_avif-0.1.0-py3-none-any.whl
└── cos_img_converter_avif-0.1.0.tar.gz
```

### 4️⃣ 上传

激活虚拟环境

```sh
 ./.venv\Scripts\activate
```

上传到pypi

```sh
twine upload dist/*
```

## 九、发布后 MCP 怎么用（最终形态）

```json
{
  "mcpServers": {
    "cos-img-converter-avif": {
      "command": "uv",
      "args": [
        "tool",
        "run",
        "cos-img-converter-avif"
      ],
      "env": {
        "COS_SECRET_ID": "...",
        "COS_SECRET_KEY": "...",
        "COS_REGION": "...",
        "COS_BUCKET": "...",
        "COS_CUSTOM_DOMAIN": "..."
      }
    }
  }
}
```

此时发生的事情是：

1. uv 自动从 **PyPI 下载**
2. 安装到隔离环境
3. 执行 `console_script`
4. MCP 连接成功

## 十、为什么 ModelScope MCP 看起来“直接用 GitHub”？

因为它 **帮你做了这几步**：

1. 拉 GitHub
2. 构建 wheel
3. 发布到自己的 registry
4. 对你透明

你自己玩 MCP / uv：

👉 **必须显式走 PyPI 或私有仓库**





