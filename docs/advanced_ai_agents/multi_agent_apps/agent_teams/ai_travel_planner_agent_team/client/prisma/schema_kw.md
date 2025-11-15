# schema.prisma - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/prisma/schema.prisma`

**Total Keywords:** 138


## A

### `Account`
- **Occurrences:** 3
- **Context:** `accounts      Account[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `accesstoken`
- **Occurrences:** 1
- **Context:** `accessToken           String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `accesstokenexpiresat`
- **Occurrences:** 1
- **Context:** `accessTokenExpiresAt  DateTime?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `account`
- **Occurrences:** 3
- **Context:** `accounts      Account[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `accountid`
- **Occurrences:** 1
- **Context:** `accountId             String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `accounts`
- **Occurrences:** 1
- **Context:** `accounts      Account[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `additionalinfo`
- **Occurrences:** 1
- **Context:** `additionalInfo   String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `adults`
- **Occurrences:** 1
- **Context:** `adults           Int             @default(1)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `agegroups`
- **Occurrences:** 1
- **Context:** `ageGroups        String[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `autoincrement`
- **Occurrences:** 1
- **Context:** `id            Int              @id @default(autoincrement())`
- **See:** [schema.prisma docs](./schema_docs.md)


## B

### `Boolean`
- **Occurrences:** 2
- **Context:** `emailVerified Boolean`
- **See:** [schema.prisma docs](./schema_docs.md)

### `beentherebefore`
- **Occurrences:** 1
- **Context:** `beenThereBefore  String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `boolean`
- **Occurrences:** 2
- **Context:** `emailVerified Boolean`
- **See:** [schema.prisma docs](./schema_docs.md)

### `budget`
- **Occurrences:** 1
- **Context:** `budget           Float`
- **See:** [schema.prisma docs](./schema_docs.md)

### `budgetcurrency`
- **Occurrences:** 1
- **Context:** `budgetCurrency   String          @default("USD")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `budgetflexible`
- **Occurrences:** 1
- **Context:** `budgetFlexible   Boolean         @default(false)`
- **See:** [schema.prisma docs](./schema_docs.md)


## C

### `Cascade`
- **Occurrences:** 5
- **Context:** `user      User     @relation(fields: [userId], references: [id], onDelete: Cascade)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `cascade`
- **Occurrences:** 5
- **Context:** `user      User     @relation(fields: [userId], references: [id], onDelete: Cascade)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `children`
- **Occurrences:** 1
- **Context:** `children         Int             @default(0)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `client`
- **Occurrences:** 2
- **Context:** `generator client {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `completed`
- **Occurrences:** 1
- **Context:** `status      String    @default("pending") // pending, processing, completed, failed`
- **See:** [schema.prisma docs](./schema_docs.md)

### `completedat`
- **Occurrences:** 1
- **Context:** `completedAt DateTime?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `created_at`
- **Occurrences:** 1
- **Context:** `created_at    DateTime?        @default(now()) @db.Timestamptz(6)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `createdat`
- **Occurrences:** 8
- **Context:** `createdAt     DateTime`
- **See:** [schema.prisma docs](./schema_docs.md)

### `cuid`
- **Occurrences:** 3
- **Context:** `id          String    @id @default(cuid())`
- **See:** [schema.prisma docs](./schema_docs.md)

### `currentstep`
- **Occurrences:** 1
- **Context:** `currentStep String?`
- **See:** [schema.prisma docs](./schema_docs.md)


## D

### `DateTime`
- **Occurrences:** 23
- **Context:** `createdAt     DateTime`
- **See:** [schema.prisma docs](./schema_docs.md)

### `database_url`
- **Occurrences:** 1
- **Context:** `url      = env("DATABASE_URL")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `datasource`
- **Occurrences:** 1
- **Context:** `datasource db {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `dateinputtype`
- **Occurrences:** 1
- **Context:** `dateInputType    String          @default("picker")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `datetime`
- **Occurrences:** 23
- **Context:** `createdAt     DateTime`
- **See:** [schema.prisma docs](./schema_docs.md)

### `default`
- **Occurrences:** 16
- **Context:** `id          String    @id @default(cuid())`
- **See:** [schema.prisma docs](./schema_docs.md)

### `destination`
- **Occurrences:** 1
- **Context:** `destination      String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `duration`
- **Occurrences:** 1
- **Context:** `duration         Int?`
- **See:** [schema.prisma docs](./schema_docs.md)


## E

### `email`
- **Occurrences:** 1
- **Context:** `email         String     @unique`
- **See:** [schema.prisma docs](./schema_docs.md)

### `emailverified`
- **Occurrences:** 1
- **Context:** `emailVerified Boolean`
- **See:** [schema.prisma docs](./schema_docs.md)

### `enum`
- **Occurrences:** 1
- **Context:** `enum plan_task_status {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `env`
- **Occurrences:** 1
- **Context:** `url      = env("DATABASE_URL")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `error`
- **Occurrences:** 2
- **Context:** `error       String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `error_message`
- **Occurrences:** 1
- **Context:** `error_message String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `expiresat`
- **Occurrences:** 2
- **Context:** `expiresAt DateTime`
- **See:** [schema.prisma docs](./schema_docs.md)


## F

### `Float`
- **Occurrences:** 1
- **Context:** `budget           Float`
- **See:** [schema.prisma docs](./schema_docs.md)

### `failed`
- **Occurrences:** 1
- **Context:** `status      String    @default("pending") // pending, processing, completed, failed`
- **See:** [schema.prisma docs](./schema_docs.md)

### `fields`
- **Occurrences:** 5
- **Context:** `user      User     @relation(fields: [userId], references: [id], onDelete: Cascade)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `float`
- **Occurrences:** 1
- **Context:** `budget           Float`
- **See:** [schema.prisma docs](./schema_docs.md)


## G

### `generated`
- **Occurrences:** 1
- **Context:** `output   = "../lib/generated/prisma"`
- **See:** [schema.prisma docs](./schema_docs.md)

### `generator`
- **Occurrences:** 1
- **Context:** `generator client {`
- **See:** [schema.prisma docs](./schema_docs.md)


## I

### `Int`
- **Occurrences:** 6
- **Context:** `duration         Int?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `identifier`
- **Occurrences:** 1
- **Context:** `identifier String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `idtoken`
- **Occurrences:** 1
- **Context:** `idToken               String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `idx_plan_tasks_status`
- **Occurrences:** 1
- **Context:** `@@index([status], map: "idx_plan_tasks_status")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `idx_plan_tasks_trip_plan_id`
- **Occurrences:** 1
- **Context:** `@@index([trip_plan_id], map: "idx_plan_tasks_trip_plan_id")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `image`
- **Occurrences:** 1
- **Context:** `image         String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `in_progress`
- **Occurrences:** 1
- **Context:** `in_progress`
- **See:** [schema.prisma docs](./schema_docs.md)

### `index`
- **Occurrences:** 2
- **Context:** `@@index([status], map: "idx_plan_tasks_status")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `input_data`
- **Occurrences:** 1
- **Context:** `input_data    Json`
- **See:** [schema.prisma docs](./schema_docs.md)

### `int`
- **Occurrences:** 6
- **Context:** `duration         Int?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `interests`
- **Occurrences:** 1
- **Context:** `interests        String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `ipaddress`
- **Occurrences:** 1
- **Context:** `ipAddress String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `itinerary`
- **Occurrences:** 1
- **Context:** `itinerary  String`
- **See:** [schema.prisma docs](./schema_docs.md)


## J

### `Json`
- **Occurrences:** 2
- **Context:** `input_data    Json`
- **See:** [schema.prisma docs](./schema_docs.md)

### `Jwks`
- **Occurrences:** 2
- **Context:** `model Jwks {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `json`
- **Occurrences:** 2
- **Context:** `input_data    Json`
- **See:** [schema.prisma docs](./schema_docs.md)

### `jwks`
- **Occurrences:** 2
- **Context:** `model Jwks {`
- **See:** [schema.prisma docs](./schema_docs.md)


## L

### `lib`
- **Occurrences:** 1
- **Context:** `output   = "../lib/generated/prisma"`
- **See:** [schema.prisma docs](./schema_docs.md)

### `lovedplaces`
- **Occurrences:** 1
- **Context:** `lovedPlaces      String?`
- **See:** [schema.prisma docs](./schema_docs.md)


## M

### `map`
- **Occurrences:** 10
- **Context:** `@@map("user")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `model`
- **Occurrences:** 9
- **Context:** `model User {`
- **See:** [schema.prisma docs](./schema_docs.md)


## N

### `name`
- **Occurrences:** 2
- **Context:** `name          String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `now`
- **Occurrences:** 5
- **Context:** `createdAt   DateTime  @default(now())`
- **See:** [schema.prisma docs](./schema_docs.md)


## O

### `ondelete`
- **Occurrences:** 5
- **Context:** `user      User     @relation(fields: [userId], references: [id], onDelete: Cascade)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `output`
- **Occurrences:** 2
- **Context:** `output   = "../lib/generated/prisma"`
- **See:** [schema.prisma docs](./schema_docs.md)

### `output_data`
- **Occurrences:** 1
- **Context:** `output_data   Json?`
- **See:** [schema.prisma docs](./schema_docs.md)


## P

### `pace`
- **Occurrences:** 1
- **Context:** `pace             Int[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `password`
- **Occurrences:** 1
- **Context:** `password              String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `pending`
- **Occurrences:** 2
- **Context:** `status      String    @default("pending") // pending, processing, completed, failed`
- **See:** [schema.prisma docs](./schema_docs.md)

### `picker`
- **Occurrences:** 1
- **Context:** `dateInputType    String          @default("picker")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `plan_task_status`
- **Occurrences:** 2
- **Context:** `status        plan_task_status`
- **See:** [schema.prisma docs](./schema_docs.md)

### `plan_tasks`
- **Occurrences:** 1
- **Context:** `model plan_tasks {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `postgresql`
- **Occurrences:** 1
- **Context:** `provider = "postgresql"`
- **See:** [schema.prisma docs](./schema_docs.md)

### `priorities`
- **Occurrences:** 1
- **Context:** `priorities       String[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `prisma`
- **Occurrences:** 2
- **Context:** `provider = "prisma-client-js"`
- **See:** [schema.prisma docs](./schema_docs.md)

### `privatekey`
- **Occurrences:** 1
- **Context:** `privateKey String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `processing`
- **Occurrences:** 1
- **Context:** `status      String    @default("pending") // pending, processing, completed, failed`
- **See:** [schema.prisma docs](./schema_docs.md)

### `provider`
- **Occurrences:** 2
- **Context:** `provider = "prisma-client-js"`
- **See:** [schema.prisma docs](./schema_docs.md)

### `providerid`
- **Occurrences:** 1
- **Context:** `providerId            String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `publickey`
- **Occurrences:** 1
- **Context:** `publicKey  String`
- **See:** [schema.prisma docs](./schema_docs.md)


## Q

### `queued`
- **Occurrences:** 1
- **Context:** `queued`
- **See:** [schema.prisma docs](./schema_docs.md)


## R

### `references`
- **Occurrences:** 5
- **Context:** `user      User     @relation(fields: [userId], references: [id], onDelete: Cascade)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `refreshtoken`
- **Occurrences:** 1
- **Context:** `refreshToken          String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `refreshtokenexpiresat`
- **Occurrences:** 1
- **Context:** `refreshTokenExpiresAt DateTime?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `relation`
- **Occurrences:** 5
- **Context:** `user      User     @relation(fields: [userId], references: [id], onDelete: Cascade)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `rooms`
- **Occurrences:** 1
- **Context:** `rooms            Int             @default(1)`
- **See:** [schema.prisma docs](./schema_docs.md)


## S

### `Session`
- **Occurrences:** 3
- **Context:** `sessions      Session[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `String`
- **Occurrences:** 54
- **Context:** `id            String     @id`
- **See:** [schema.prisma docs](./schema_docs.md)

### `scope`
- **Occurrences:** 1
- **Context:** `scope                 String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `session`
- **Occurrences:** 3
- **Context:** `sessions      Session[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `sessions`
- **Occurrences:** 1
- **Context:** `sessions      Session[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `startedat`
- **Occurrences:** 1
- **Context:** `startedAt   DateTime?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `startinglocation`
- **Occurrences:** 1
- **Context:** `startingLocation String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `status`
- **Occurrences:** 4
- **Context:** `status      String    @default("pending") // pending, processing, completed, failed`
- **See:** [schema.prisma docs](./schema_docs.md)

### `string`
- **Occurrences:** 54
- **Context:** `id            String     @id`
- **See:** [schema.prisma docs](./schema_docs.md)

### `success`
- **Occurrences:** 1
- **Context:** `success`
- **See:** [schema.prisma docs](./schema_docs.md)

### `summary`
- **Occurrences:** 1
- **Context:** `summary    String?`
- **See:** [schema.prisma docs](./schema_docs.md)


## T

### `Timestamptz`
- **Occurrences:** 2
- **Context:** `created_at    DateTime?        @default(now()) @db.Timestamptz(6)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `TripPlan`
- **Occurrences:** 6
- **Context:** `tripPlans     TripPlan[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `TripPlanOutput`
- **Occurrences:** 2
- **Context:** `model TripPlanOutput {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `TripPlanStatus`
- **Occurrences:** 2
- **Context:** `model TripPlanStatus {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `task_type`
- **Occurrences:** 1
- **Context:** `task_type     String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `timestamptz`
- **Occurrences:** 2
- **Context:** `created_at    DateTime?        @default(now()) @db.Timestamptz(6)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `token`
- **Occurrences:** 1
- **Context:** `token     String   @unique`
- **See:** [schema.prisma docs](./schema_docs.md)

### `traveldatesend`
- **Occurrences:** 1
- **Context:** `travelDatesEnd   String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `traveldatesstart`
- **Occurrences:** 1
- **Context:** `travelDatesStart String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `travelingwith`
- **Occurrences:** 1
- **Context:** `travelingWith    String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `travelstyle`
- **Occurrences:** 1
- **Context:** `travelStyle      String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `trip_plan`
- **Occurrences:** 1
- **Context:** `@@map("trip_plan")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `trip_plan_id`
- **Occurrences:** 2
- **Context:** `trip_plan_id  String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `trip_plan_output`
- **Occurrences:** 1
- **Context:** `@@map("trip_plan_output")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `trip_plan_status`
- **Occurrences:** 1
- **Context:** `@@map("trip_plan_status")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `tripplan`
- **Occurrences:** 6
- **Context:** `tripPlans     TripPlan[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `tripplanid`
- **Occurrences:** 4
- **Context:** `tripPlanId  String    @unique`
- **See:** [schema.prisma docs](./schema_docs.md)

### `tripplanoutput`
- **Occurrences:** 2
- **Context:** `model TripPlanOutput {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `tripplans`
- **Occurrences:** 1
- **Context:** `tripPlans     TripPlan[]`
- **See:** [schema.prisma docs](./schema_docs.md)

### `tripplanstatus`
- **Occurrences:** 2
- **Context:** `model TripPlanStatus {`
- **See:** [schema.prisma docs](./schema_docs.md)


## U

### `USD`
- **Occurrences:** 1
- **Context:** `budgetCurrency   String          @default("USD")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `User`
- **Occurrences:** 8
- **Context:** `model User {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `unique`
- **Occurrences:** 4
- **Context:** `email         String     @unique`
- **See:** [schema.prisma docs](./schema_docs.md)

### `updated_at`
- **Occurrences:** 1
- **Context:** `updated_at    DateTime?        @default(now()) @db.Timestamptz(6)`
- **See:** [schema.prisma docs](./schema_docs.md)

### `updatedat`
- **Occurrences:** 10
- **Context:** `updatedAt     DateTime`
- **See:** [schema.prisma docs](./schema_docs.md)

### `url`
- **Occurrences:** 1
- **Context:** `url      = env("DATABASE_URL")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `usd`
- **Occurrences:** 1
- **Context:** `budgetCurrency   String          @default("USD")`
- **See:** [schema.prisma docs](./schema_docs.md)

### `user`
- **Occurrences:** 8
- **Context:** `model User {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `useragent`
- **Occurrences:** 1
- **Context:** `userAgent String?`
- **See:** [schema.prisma docs](./schema_docs.md)

### `userid`
- **Occurrences:** 6
- **Context:** `userId    String`
- **See:** [schema.prisma docs](./schema_docs.md)


## V

### `Verification`
- **Occurrences:** 2
- **Context:** `model Verification {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `value`
- **Occurrences:** 1
- **Context:** `value      String`
- **See:** [schema.prisma docs](./schema_docs.md)

### `verification`
- **Occurrences:** 2
- **Context:** `model Verification {`
- **See:** [schema.prisma docs](./schema_docs.md)

### `vibes`
- **Occurrences:** 1
- **Context:** `vibes            String[]`
- **See:** [schema.prisma docs](./schema_docs.md)

