import express from "express";

import {
	createMonitor,
	sendHeartbeat,
	pauseMonitor,
	checkMonitor,
} from "../controllers/monitor.controller.js";

import { validateRequest } from "../middleware/validateRequest.js";
import { createMonitorSchema } from "../validators/monitor.validator.js";

const router = express.Router();

router.post("/", validateRequest(createMonitorSchema), createMonitor);
router.post("/:id/heartbeat", sendHeartbeat);
router.post("/:id/pause", pauseMonitor);
router.get("/:id", checkMonitor);

export default router;
