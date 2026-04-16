# Python TCP 协议通信项目

## 项目简介

这是一个使用 Python 实现的简单 TCP 文本协议服务。服务端接收客户端消息后，会按协议返回对应结果。

当前已完成的核心命令：

- `PING` -> `PONG`
- `ECHO <text>` -> 返回原文本
- `UPPER <text>` -> 返回大写文本
- `ADD <a> <b>` -> 返回两个整数之和

## 我完成的内容

- 阅读 `TASK.md` 和测试文件，确认协议要求
- 补全 [protocol.py](./protocol.py) 中 `ECHO`、`UPPER`、`ADD` 的处理逻辑
- 处理 `ADD` 参数不合法时的错误返回
- 新增 `tests/conftest.py`，解决 `pytest` 导入项目模块的问题
- 调整 `server.py` 和 `client_example.py`，支持通过环境变量配置地址和端口，减少端口冲突带来的运行问题

## 项目结构

- `server.py`：TCP 服务端
- `client_example.py`：客户端示例
- `protocol.py`：协议处理逻辑
- `tests/test_protocol.py`：核心测试
- `report.md`：本次任务说明
- `ai-usage.md`：AI 使用记录

## 运行方式

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动服务端

默认启动方式：

```bash
python server.py
```

如果本机 `9090` 端口已被占用，可以临时指定端口：

```bash
TCP_PORT=19090 python server.py
```

也可以同时指定地址：

```bash
TCP_HOST=127.0.0.1 TCP_PORT=19090 python server.py
```

### 3. 运行客户端示例

默认连接 `127.0.0.1:9090`：

```bash
python client_example.py
```

如果服务端使用了自定义端口，客户端也使用相同环境变量：

```bash
TCP_PORT=19090 python client_example.py
```

### 4. 运行测试

```bash
pytest
```

## 实现思路

这个项目保持了原有结构，没有重写主架构。主要做法是根据测试要求补全协议处理逻辑，并保证错误输入时返回明确的错误信息。

为了让程序在不同环境下更容易运行，我保留了原来的默认地址和端口，同时增加了环境变量配置方式，这样在默认端口被占用时也能直接启动服务。

## 验证结果

- `pytest` 结果：`7 passed`
- 已验证服务端可以启动，并能正确处理客户端发送的 `ADD 2 3` 请求，返回 `5`
