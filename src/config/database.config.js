import { PrismaBetterSqlite3 } from "@prisma/adapter-better-sqlite3";
import { PrismaClient } from "@prisma/client";

const connectionURI = `${process.env.DATABASE_URL}`;

const adapter = new PrismaBetterSqlite3({ url: connectionURI });
const prisma = new PrismaClient({ adapter });

export { prisma };
