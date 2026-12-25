from __future__ import annotations
import asyncio
import time

def sync_ask(user_id: int) -> str:
    time.sleep(0.3)                            # 同步死等：别人全干瞪眼
    return f"用户{user_id}收到回复"

async def async_ask(user_id: int) -> str:
    await asyncio.sleep(0.3)                   # 异步交出控制权：同时接待下一个人！
    return f"用户{user_id}收到回复"

async def main() -> None:
    t0 = time.perf_counter()
    for uid in [1, 2, 3]:
        sync_ask(uid)
    print(f"同步处理 3 个用户总耗时: {time.perf_counter() - t0:.2f} 秒")

    t1 = time.perf_counter()
    await asyncio.gather(async_ask(1), async_ask(2), async_ask(3))
    print(f"异步处理 3 个用户总耗时: {time.perf_counter() - t1:.2f} 秒")

if __name__ == "__main__":
    asyncio.run(main())