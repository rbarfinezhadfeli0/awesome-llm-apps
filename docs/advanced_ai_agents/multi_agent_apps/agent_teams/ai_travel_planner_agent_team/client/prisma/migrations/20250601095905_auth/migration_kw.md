# migration.sql - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/prisma/migrations/20250601095905_auth/migration.sql`

**Total Keywords:** 80


## A

### `ADD`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `ALTER`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `AddForeignKey`
- **Occurrences:** 2
- **Context:** `-- AddForeignKey`
- **See:** [migration.sql docs](./migration_docs.md)

### `accesstoken`
- **Occurrences:** 1
- **Context:** `"accessToken" TEXT,`
- **See:** [migration.sql docs](./migration_docs.md)

### `accesstokenexpiresat`
- **Occurrences:** 1
- **Context:** `"accessTokenExpiresAt" TIMESTAMP(3),`
- **See:** [migration.sql docs](./migration_docs.md)

### `account`
- **Occurrences:** 2
- **Context:** `CREATE TABLE "account" (`
- **See:** [migration.sql docs](./migration_docs.md)

### `account_pkey`
- **Occurrences:** 1
- **Context:** `CONSTRAINT "account_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)

### `account_userid_fkey`
- **Occurrences:** 1
- **Context:** `ALTER TABLE "account" ADD CONSTRAINT "account_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `accountid`
- **Occurrences:** 1
- **Context:** `"accountId" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `add`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `addforeignkey`
- **Occurrences:** 2
- **Context:** `-- AddForeignKey`
- **See:** [migration.sql docs](./migration_docs.md)

### `alter`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)


## B

### `BOOLEAN`
- **Occurrences:** 1
- **Context:** `"emailVerified" BOOLEAN NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `boolean`
- **Occurrences:** 1
- **Context:** `"emailVerified" BOOLEAN NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)


## C

### `CASCADE`
- **Occurrences:** 4
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `CONSTRAINT`
- **Occurrences:** 7
- **Context:** `CONSTRAINT "user_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)

### `CREATE`
- **Occurrences:** 7
- **Context:** `CREATE TABLE "user" (`
- **See:** [migration.sql docs](./migration_docs.md)

### `CreateIndex`
- **Occurrences:** 2
- **Context:** `-- CreateIndex`
- **See:** [migration.sql docs](./migration_docs.md)

### `CreateTable`
- **Occurrences:** 5
- **Context:** `-- CreateTable`
- **See:** [migration.sql docs](./migration_docs.md)

### `cascade`
- **Occurrences:** 4
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `constraint`
- **Occurrences:** 7
- **Context:** `CONSTRAINT "user_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)

### `create`
- **Occurrences:** 7
- **Context:** `CREATE TABLE "user" (`
- **See:** [migration.sql docs](./migration_docs.md)

### `createdat`
- **Occurrences:** 5
- **Context:** `"createdAt" TIMESTAMP(3) NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `createindex`
- **Occurrences:** 2
- **Context:** `-- CreateIndex`
- **See:** [migration.sql docs](./migration_docs.md)

### `createtable`
- **Occurrences:** 5
- **Context:** `-- CreateTable`
- **See:** [migration.sql docs](./migration_docs.md)


## D

### `DELETE`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `delete`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)


## E

### `email`
- **Occurrences:** 2
- **Context:** `"email" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `emailverified`
- **Occurrences:** 1
- **Context:** `"emailVerified" BOOLEAN NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `expiresat`
- **Occurrences:** 2
- **Context:** `"expiresAt" TIMESTAMP(3) NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)


## F

### `FOREIGN`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `foreign`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)


## I

### `INDEX`
- **Occurrences:** 2
- **Context:** `CREATE UNIQUE INDEX "user_email_key" ON "user"("email");`
- **See:** [migration.sql docs](./migration_docs.md)

### `identifier`
- **Occurrences:** 1
- **Context:** `"identifier" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `idtoken`
- **Occurrences:** 1
- **Context:** `"idToken" TEXT,`
- **See:** [migration.sql docs](./migration_docs.md)

### `image`
- **Occurrences:** 1
- **Context:** `"image" TEXT,`
- **See:** [migration.sql docs](./migration_docs.md)

### `index`
- **Occurrences:** 2
- **Context:** `CREATE UNIQUE INDEX "user_email_key" ON "user"("email");`
- **See:** [migration.sql docs](./migration_docs.md)

### `ipaddress`
- **Occurrences:** 1
- **Context:** `"ipAddress" TEXT,`
- **See:** [migration.sql docs](./migration_docs.md)


## J

### `jwks`
- **Occurrences:** 1
- **Context:** `CREATE TABLE "jwks" (`
- **See:** [migration.sql docs](./migration_docs.md)

### `jwks_pkey`
- **Occurrences:** 1
- **Context:** `CONSTRAINT "jwks_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)


## K

### `KEY`
- **Occurrences:** 7
- **Context:** `CONSTRAINT "user_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)

### `key`
- **Occurrences:** 7
- **Context:** `CONSTRAINT "user_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)


## N

### `NOT`
- **Occurrences:** 26
- **Context:** `"id" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `name`
- **Occurrences:** 1
- **Context:** `"name" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `not`
- **Occurrences:** 26
- **Context:** `"id" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)


## P

### `PRIMARY`
- **Occurrences:** 5
- **Context:** `CONSTRAINT "user_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)

### `password`
- **Occurrences:** 1
- **Context:** `"password" TEXT,`
- **See:** [migration.sql docs](./migration_docs.md)

### `primary`
- **Occurrences:** 5
- **Context:** `CONSTRAINT "user_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)

### `privatekey`
- **Occurrences:** 1
- **Context:** `"privateKey" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `providerid`
- **Occurrences:** 1
- **Context:** `"providerId" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `publickey`
- **Occurrences:** 1
- **Context:** `"publicKey" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)


## R

### `REFERENCES`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `references`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `refreshtoken`
- **Occurrences:** 1
- **Context:** `"refreshToken" TEXT,`
- **See:** [migration.sql docs](./migration_docs.md)

### `refreshtokenexpiresat`
- **Occurrences:** 1
- **Context:** `"refreshTokenExpiresAt" TIMESTAMP(3),`
- **See:** [migration.sql docs](./migration_docs.md)


## S

### `scope`
- **Occurrences:** 1
- **Context:** `"scope" TEXT,`
- **See:** [migration.sql docs](./migration_docs.md)

### `session`
- **Occurrences:** 3
- **Context:** `CREATE TABLE "session" (`
- **See:** [migration.sql docs](./migration_docs.md)

### `session_pkey`
- **Occurrences:** 1
- **Context:** `CONSTRAINT "session_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)

### `session_token_key`
- **Occurrences:** 1
- **Context:** `CREATE UNIQUE INDEX "session_token_key" ON "session"("token");`
- **See:** [migration.sql docs](./migration_docs.md)

### `session_userid_fkey`
- **Occurrences:** 1
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)


## T

### `TABLE`
- **Occurrences:** 7
- **Context:** `CREATE TABLE "user" (`
- **See:** [migration.sql docs](./migration_docs.md)

### `TEXT`
- **Occurrences:** 24
- **Context:** `"id" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `TIMESTAMP`
- **Occurrences:** 13
- **Context:** `"createdAt" TIMESTAMP(3) NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `table`
- **Occurrences:** 7
- **Context:** `CREATE TABLE "user" (`
- **See:** [migration.sql docs](./migration_docs.md)

### `text`
- **Occurrences:** 24
- **Context:** `"id" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `timestamp`
- **Occurrences:** 13
- **Context:** `"createdAt" TIMESTAMP(3) NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `token`
- **Occurrences:** 2
- **Context:** `"token" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)


## U

### `UNIQUE`
- **Occurrences:** 2
- **Context:** `CREATE UNIQUE INDEX "user_email_key" ON "user"("email");`
- **See:** [migration.sql docs](./migration_docs.md)

### `UPDATE`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `unique`
- **Occurrences:** 2
- **Context:** `CREATE UNIQUE INDEX "user_email_key" ON "user"("email");`
- **See:** [migration.sql docs](./migration_docs.md)

### `update`
- **Occurrences:** 2
- **Context:** `ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"(...`
- **See:** [migration.sql docs](./migration_docs.md)

### `updatedat`
- **Occurrences:** 4
- **Context:** `"updatedAt" TIMESTAMP(3) NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `user`
- **Occurrences:** 4
- **Context:** `CREATE TABLE "user" (`
- **See:** [migration.sql docs](./migration_docs.md)

### `user_email_key`
- **Occurrences:** 1
- **Context:** `CREATE UNIQUE INDEX "user_email_key" ON "user"("email");`
- **See:** [migration.sql docs](./migration_docs.md)

### `user_pkey`
- **Occurrences:** 1
- **Context:** `CONSTRAINT "user_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)

### `useragent`
- **Occurrences:** 1
- **Context:** `"userAgent" TEXT,`
- **See:** [migration.sql docs](./migration_docs.md)

### `userid`
- **Occurrences:** 4
- **Context:** `"userId" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)


## V

### `value`
- **Occurrences:** 1
- **Context:** `"value" TEXT NOT NULL,`
- **See:** [migration.sql docs](./migration_docs.md)

### `verification`
- **Occurrences:** 1
- **Context:** `CREATE TABLE "verification" (`
- **See:** [migration.sql docs](./migration_docs.md)

### `verification_pkey`
- **Occurrences:** 1
- **Context:** `CONSTRAINT "verification_pkey" PRIMARY KEY ("id")`
- **See:** [migration.sql docs](./migration_docs.md)

