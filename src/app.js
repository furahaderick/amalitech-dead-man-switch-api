import express from "express";

import { errorHandler, validationErrorHandler } from "./middleware/errorHandlers.js";
import monitorRoutes from "./routes/monitor.routes.js";

const app = express();

app.use(express.json());

app.use("/api/monitors", monitorRoutes);

app.use(validationErrorHandler);
app.use(errorHandler);

export default app;
