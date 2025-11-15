# celery_app.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/celery_app.py`

**Total Keywords:** 90


## A

### `acquired`
- **Occurrences:** 3
- **Context:** `acquired = redis_client.set(lock_key, "1", nx=True, ex=REDIS_LOCK_EXP_TIME_SEC)`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `already`
- **Occurrences:** 1
- **Context:** `"response": "This session is already processing a message. Please wait.",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `app`
- **Occurrences:** 2
- **Context:** `app = Celery("beifong_tasks", broker=f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}", backend=f"redi...`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `args`
- **Occurrences:** 5
- **Context:** `def __call__(self, *args, **kwargs):`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## B

### `backend`
- **Occurrences:** 1
- **Context:** `app = Celery("beifong_tasks", broker=f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}", backend=f"redi...`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `beifong_tasks`
- **Occurrences:** 1
- **Context:** `app = Celery("beifong_tasks", broker=f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}", backend=f"redi...`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `broker`
- **Occurrences:** 1
- **Context:** `app = Celery("beifong_tasks", broker=f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}", backend=f"redi...`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `busy`
- **Occurrences:** 2
- **Context:** `"error": "Session busy",`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## C

### `Celery`
- **Occurrences:** 3
- **Context:** `from celery import Celery, Task`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `celery`
- **Occurrences:** 3
- **Context:** `from celery import Celery, Task`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `chat`
- **Occurrences:** 1
- **Context:** `"process_type": "chat",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `checking`
- **Occurrences:** 1
- **Context:** `print(f"Error checking lock time: {e}")`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class SessionLockedTask(Task):`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `conf`
- **Occurrences:** 1
- **Context:** `app.conf.update(`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## D

### `decode`
- **Occurrences:** 1
- **Context:** `lock_data = json.loads(lock_info.decode("utf-8"))`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `def`
- **Occurrences:** 1
- **Context:** `def __call__(self, *args, **kwargs):`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `delete`
- **Occurrences:** 4
- **Context:** `redis_client.delete(lock_key)`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `dotenv`
- **Occurrences:** 1
- **Context:** `from dotenv import load_dotenv`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `dumps`
- **Occurrences:** 1
- **Context:** `redis_client.set(f"lock_info:{session_id}", json.dumps(lock_data), ex=REDIS_LOCK_INFO_EXP_TIME_SEC)`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## E

### `Error`
- **Occurrences:** 2
- **Context:** `print(f"Error checking lock time: {e}")`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `environ`
- **Occurrences:** 3
- **Context:** `REDIS_HOST = os.environ.get("REDIS_HOST", "localhost")`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `error`
- **Occurrences:** 2
- **Context:** `print(f"Error checking lock time: {e}")`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `except`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError) as e:`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## F

### `finally`
- **Occurrences:** 1
- **Context:** `finally:`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## G

### `get`
- **Occurrences:** 6
- **Context:** `REDIS_HOST = os.environ.get("REDIS_HOST", "localhost")`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## H

### `hasattr`
- **Occurrences:** 1
- **Context:** `lock_data = {"timestamp": time.time(), "task_id": self.request.id if hasattr(self, "request") else N...`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `host`
- **Occurrences:** 1
- **Context:** `redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB + 1)`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## I

### `int`
- **Occurrences:** 2
- **Context:** `REDIS_PORT = int(os.environ.get("REDIS_PORT", 6379))`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `is_processing`
- **Occurrences:** 1
- **Context:** `"is_processing": True,`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## J

### `json`
- **Occurrences:** 3
- **Context:** `import json`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## K

### `kwargs`
- **Occurrences:** 4
- **Context:** `def __call__(self, *args, **kwargs):`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## L

### `load_dotenv`
- **Occurrences:** 2
- **Context:** `from dotenv import load_dotenv`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `loads`
- **Occurrences:** 1
- **Context:** `lock_data = json.loads(lock_info.decode("utf-8"))`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `localhost`
- **Occurrences:** 1
- **Context:** `REDIS_HOST = os.environ.get("REDIS_HOST", "localhost")`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `lock`
- **Occurrences:** 2
- **Context:** `lock_key = f"lock:{session_id}"`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `lock_data`
- **Occurrences:** 4
- **Context:** `lock_data = json.loads(lock_info.decode("utf-8"))`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `lock_info`
- **Occurrences:** 7
- **Context:** `lock_info = redis_client.get(f"lock_info:{session_id}")`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `lock_key`
- **Occurrences:** 4
- **Context:** `lock_key = f"lock:{session_id}"`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `lock_time`
- **Occurrences:** 2
- **Context:** `lock_time = lock_data.get("timestamp", 0)`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## M

### `message`
- **Occurrences:** 1
- **Context:** `"response": "This session is already processing a message. Please wait.",`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## N

### `not`
- **Occurrences:** 2
- **Context:** `if not session_id:`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## P

### `Please`
- **Occurrences:** 1
- **Context:** `"response": "This session is already processing a message. Please wait.",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `please`
- **Occurrences:** 1
- **Context:** `"response": "This session is already processing a message. Please wait.",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `port`
- **Occurrences:** 1
- **Context:** `redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB + 1)`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `print`
- **Occurrences:** 1
- **Context:** `print(f"Error checking lock time: {e}")`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `process_type`
- **Occurrences:** 1
- **Context:** `"process_type": "chat",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `processing`
- **Occurrences:** 1
- **Context:** `"response": "This session is already processing a message. Please wait.",`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## R

### `Redis`
- **Occurrences:** 5
- **Context:** `import redis`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `redis`
- **Occurrences:** 5
- **Context:** `import redis`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `redis_client`
- **Occurrences:** 8
- **Context:** `redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB + 1)`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `redis_db`
- **Occurrences:** 5
- **Context:** `REDIS_DB = int(os.environ.get("REDIS_DB", 0))`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `redis_host`
- **Occurrences:** 5
- **Context:** `REDIS_HOST = os.environ.get("REDIS_HOST", "localhost")`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `redis_lock_exp_time_sec`
- **Occurrences:** 2
- **Context:** `REDIS_LOCK_EXP_TIME_SEC = 60 * 10`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `redis_lock_info_exp_time_sec`
- **Occurrences:** 2
- **Context:** `REDIS_LOCK_INFO_EXP_TIME_SEC = 60 * 15`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `redis_port`
- **Occurrences:** 5
- **Context:** `REDIS_PORT = int(os.environ.get("REDIS_PORT", 6379))`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `request`
- **Occurrences:** 2
- **Context:** `lock_data = {"timestamp": time.time(), "task_id": self.request.id if hasattr(self, "request") else N...`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `response`
- **Occurrences:** 1
- **Context:** `"response": "This session is already processing a message. Please wait.",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `result_expires`
- **Occurrences:** 1
- **Context:** `result_expires=60 * 2,`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## S

### `Session`
- **Occurrences:** 2
- **Context:** `"error": "Session busy",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `SessionLockedTask`
- **Occurrences:** 1
- **Context:** `class SessionLockedTask(Task):`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `self`
- **Occurrences:** 3
- **Context:** `def __call__(self, *args, **kwargs):`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `session`
- **Occurrences:** 2
- **Context:** `"error": "Session busy",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `session_id`
- **Occurrences:** 10
- **Context:** `session_id = args[0] if args else kwargs.get("session_id")`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `session_state`
- **Occurrences:** 1
- **Context:** `"session_state": "{}",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `sessionlockedtask`
- **Occurrences:** 1
- **Context:** `class SessionLockedTask(Task):`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `set`
- **Occurrences:** 2
- **Context:** `acquired = redis_client.set(lock_key, "1", nx=True, ex=REDIS_LOCK_EXP_TIME_SEC)`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `stage`
- **Occurrences:** 1
- **Context:** `"stage": "busy",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `stale_lock_threshold_sec`
- **Occurrences:** 2
- **Context:** `STALE_LOCK_THRESHOLD_SEC = 60 * 15`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `super`
- **Occurrences:** 2
- **Context:** `return super().__call__(*args, **kwargs)`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## T

### `Task`
- **Occurrences:** 2
- **Context:** `from celery import Celery, Task`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `This`
- **Occurrences:** 1
- **Context:** `"response": "This session is already processing a message. Please wait.",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `TypeError`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError) as e:`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `task`
- **Occurrences:** 2
- **Context:** `from celery import Celery, Task`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `task_acks_late`
- **Occurrences:** 1
- **Context:** `task_acks_late=True,`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `task_id`
- **Occurrences:** 1
- **Context:** `lock_data = {"timestamp": time.time(), "task_id": self.request.id if hasattr(self, "request") else N...`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `task_soft_time_limit`
- **Occurrences:** 1
- **Context:** `task_soft_time_limit=540,`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `task_time_limit`
- **Occurrences:** 1
- **Context:** `task_time_limit=600,`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `task_track_started`
- **Occurrences:** 1
- **Context:** `task_track_started=True,`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `this`
- **Occurrences:** 1
- **Context:** `"response": "This session is already processing a message. Please wait.",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `time`
- **Occurrences:** 6
- **Context:** `import time`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `timestamp`
- **Occurrences:** 2
- **Context:** `lock_time = lock_data.get("timestamp", 0)`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `try`
- **Occurrences:** 2
- **Context:** `try:`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `typeerror`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError) as e:`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## U

### `update`
- **Occurrences:** 1
- **Context:** `app.conf.update(`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `utf`
- **Occurrences:** 1
- **Context:** `lock_data = json.loads(lock_info.decode("utf-8"))`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## V

### `ValueError`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError) as e:`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `valueerror`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError) as e:`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## W

### `wait`
- **Occurrences:** 1
- **Context:** `"response": "This session is already processing a message. Please wait.",`
- **See:** [celery_app.py docs](./celery_app_docs.md)

### `worker_concurrency`
- **Occurrences:** 1
- **Context:** `worker_concurrency=2,`
- **See:** [celery_app.py docs](./celery_app_docs.md)


## _

### `__call__`
- **Occurrences:** 3
- **Context:** `def __call__(self, *args, **kwargs):`
- **See:** [celery_app.py docs](./celery_app_docs.md)

