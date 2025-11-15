# chat-api.step.ts - Keywords

**File:** `advanced_llm_apps/chat_with_X_tutorials/streaming_ai_chatbot/steps/chat-api.step.ts`

**Total Keywords:** 77


## A

### `ApiRouteConfig`
- **Occurrences:** 2
- **Context:** `import { ApiRouteConfig, Handlers } from 'motia'`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `aiResponse`
- **Occurrences:** 2
- **Context:** `const aiResponse = await streams.conversation.set(conversationId, assistantMessageId, {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `airesponse`
- **Occurrences:** 2
- **Context:** `const aiResponse = await streams.conversation.set(conversationId, assistantMessageId, {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `api`
- **Occurrences:** 1
- **Context:** `type: 'api',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `apirouteconfig`
- **Occurrences:** 2
- **Context:** `import { ApiRouteConfig, Handlers } from 'motia'`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `assistant`
- **Occurrences:** 1
- **Context:** `from: 'assistant',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `assistantMessageId`
- **Occurrences:** 4
- **Context:** `const assistantMessageId = crypto.randomUUID()`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `assistantmessageid`
- **Occurrences:** 4
- **Context:** `const assistantMessageId = crypto.randomUUID()`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `async`
- **Occurrences:** 1
- **Context:** `export const handler: Handlers['ChatApi'] = async (req, { logger, emit, streams }) => {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `await`
- **Occurrences:** 3
- **Context:** `await streams.conversation.set(conversationId, userMessageId, {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## B

### `body`
- **Occurrences:** 5
- **Context:** `const conversationId = req.body.conversationId || crypto.randomUUID()`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `bodyschema`
- **Occurrences:** 1
- **Context:** `bodySchema: inputSchema,`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## C

### `ChatApi`
- **Occurrences:** 2
- **Context:** `name: 'ChatApi',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `chat`
- **Occurrences:** 6
- **Context:** `path: '/chat',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `chatapi`
- **Occurrences:** 2
- **Context:** `name: 'ChatApi',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `chatbot`
- **Occurrences:** 1
- **Context:** `description: 'Send a message to the AI chatbot',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `completed`
- **Occurrences:** 1
- **Context:** `status: 'completed',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `export const config: ApiRouteConfig = {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `const`
- **Occurrences:** 7
- **Context:** `const inputSchema = z.object({`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `conversation`
- **Occurrences:** 3
- **Context:** `import { conversationSchema } from './conversation.stream'`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `conversationId`
- **Occurrences:** 8
- **Context:** `conversationId: z.string().optional(),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `conversationid`
- **Occurrences:** 8
- **Context:** `conversationId: z.string().optional(),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `conversationschema`
- **Occurrences:** 2
- **Context:** `import { conversationSchema } from './conversation.stream'`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `created`
- **Occurrences:** 1
- **Context:** `status: 'created',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `crypto`
- **Occurrences:** 3
- **Context:** `const conversationId = req.body.conversationId || crypto.randomUUID()`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## D

### `Date`
- **Occurrences:** 2
- **Context:** `timestamp: new Date().toISOString(),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `data`
- **Occurrences:** 1
- **Context:** `data: {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `date`
- **Occurrences:** 2
- **Context:** `timestamp: new Date().toISOString(),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `description: 'Send a message to the AI chatbot',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## E

### `emit`
- **Occurrences:** 2
- **Context:** `export const handler: Handlers['ChatApi'] = async (req, { logger, emit, streams }) => {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `emits`
- **Occurrences:** 1
- **Context:** `emits: ['chat-message'],`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `export`
- **Occurrences:** 2
- **Context:** `export const config: ApiRouteConfig = {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## F

### `flows`
- **Occurrences:** 1
- **Context:** `flows: ['chat'],`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## H

### `Handlers`
- **Occurrences:** 2
- **Context:** `import { ApiRouteConfig, Handlers } from 'motia'`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `handler`
- **Occurrences:** 1
- **Context:** `export const handler: Handlers['ChatApi'] = async (req, { logger, emit, streams }) => {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `handlers`
- **Occurrences:** 2
- **Context:** `import { ApiRouteConfig, Handlers } from 'motia'`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## I

### `info`
- **Occurrences:** 2
- **Context:** `logger.info('New chat message received', {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `inputSchema`
- **Occurrences:** 2
- **Context:** `const inputSchema = z.object({`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `inputschema`
- **Occurrences:** 2
- **Context:** `const inputSchema = z.object({`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## L

### `logger`
- **Occurrences:** 3
- **Context:** `export const handler: Handlers['ChatApi'] = async (req, { logger, emit, streams }) => {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## M

### `Message`
- **Occurrences:** 13
- **Context:** `message: z.string().min(1, 'Message is required'),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `message`
- **Occurrences:** 13
- **Context:** `message: z.string().min(1, 'Message is required'),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `messageid`
- **Occurrences:** 1
- **Context:** `messageId: assistantMessageId,`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `method`
- **Occurrences:** 1
- **Context:** `method: 'POST',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `min`
- **Occurrences:** 1
- **Context:** `message: z.string().min(1, 'Message is required'),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `motia`
- **Occurrences:** 1
- **Context:** `import { ApiRouteConfig, Handlers } from 'motia'`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## N

### `New`
- **Occurrences:** 3
- **Context:** `logger.info('New chat message received', {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `name`
- **Occurrences:** 1
- **Context:** `name: 'ChatApi',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `new`
- **Occurrences:** 3
- **Context:** `logger.info('New chat message received', {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## O

### `object`
- **Occurrences:** 1
- **Context:** `const inputSchema = z.object({`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `optional`
- **Occurrences:** 1
- **Context:** `conversationId: z.string().optional(),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## P

### `POST`
- **Occurrences:** 1
- **Context:** `method: 'POST',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `path`
- **Occurrences:** 1
- **Context:** `path: '/chat',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `post`
- **Occurrences:** 1
- **Context:** `method: 'POST',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## R

### `Returning`
- **Occurrences:** 1
- **Context:** `logger.info('Returning chat response', {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `randomuuid`
- **Occurrences:** 3
- **Context:** `const conversationId = req.body.conversationId || crypto.randomUUID()`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `received`
- **Occurrences:** 1
- **Context:** `logger.info('New chat message received', {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `req`
- **Occurrences:** 5
- **Context:** `export const handler: Handlers['ChatApi'] = async (req, { logger, emit, streams }) => {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `required`
- **Occurrences:** 1
- **Context:** `message: z.string().min(1, 'Message is required'),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `response`
- **Occurrences:** 1
- **Context:** `logger.info('Returning chat response', {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `responseschema`
- **Occurrences:** 1
- **Context:** `responseSchema: {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `returning`
- **Occurrences:** 1
- **Context:** `logger.info('Returning chat response', {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## S

### `Send`
- **Occurrences:** 1
- **Context:** `description: 'Send a message to the AI chatbot',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `send`
- **Occurrences:** 1
- **Context:** `description: 'Send a message to the AI chatbot',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `set`
- **Occurrences:** 2
- **Context:** `await streams.conversation.set(conversationId, userMessageId, {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `status`
- **Occurrences:** 3
- **Context:** `status: 'completed',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `stream`
- **Occurrences:** 1
- **Context:** `import { conversationSchema } from './conversation.stream'`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `streams`
- **Occurrences:** 3
- **Context:** `export const handler: Handlers['ChatApi'] = async (req, { logger, emit, streams }) => {`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `string`
- **Occurrences:** 2
- **Context:** `message: z.string().min(1, 'Message is required'),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## T

### `timestamp`
- **Occurrences:** 2
- **Context:** `timestamp: new Date().toISOString(),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `toisostring`
- **Occurrences:** 2
- **Context:** `timestamp: new Date().toISOString(),`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `topic`
- **Occurrences:** 1
- **Context:** `topic: 'chat-message',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `type`
- **Occurrences:** 1
- **Context:** `type: 'api',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## U

### `user`
- **Occurrences:** 1
- **Context:** `from: 'user',`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `userMessageId`
- **Occurrences:** 2
- **Context:** `const userMessageId = crypto.randomUUID()`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

### `usermessageid`
- **Occurrences:** 2
- **Context:** `const userMessageId = crypto.randomUUID()`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)


## Z

### `zod`
- **Occurrences:** 1
- **Context:** `import { z } from 'zod'`
- **See:** [chat-api.step.ts docs](./chat-api.step_docs.md)

