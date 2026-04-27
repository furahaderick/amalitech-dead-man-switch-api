import expressAsyncHandler from "express-async-handler";

import { prisma } from "../config/database.config.js";

import {
	startTimer,
	resetTimer,
	stopTimer,
} from "../services/timer.service.js";

import { triggerAlert } from "../utils/alert.js";
import { StatusCodes } from "http-status-codes";

const handleTimerExpiry = async (id) => {
	await prisma.monitor.update({
		where: { id },
		data: { status: "DOWN" },
	});

	triggerAlert(id);
};

// Create new monitor
export const createMonitor = expressAsyncHandler(async (req, res) => {
	const { id, timeout, alert_email } = req.body;

	// Check for duplicate monitor
	const existingMonitor = await prisma.monitor.findUnique({ where: { id } });
	if (existingMonitor)
		return res
			.status(StatusCodes.BAD_REQUEST)
			.json({ error: `Monitor with ID ${id} already exists` });

	const newMonitor = await prisma.monitor.create({
		data: { id, timeout, alertEmail: alert_email },
	});

	startTimer(id, timeout, handleTimerExpiry);

	res.status(StatusCodes.CREATED).json({
		message: "Monitor created",
		monitor: newMonitor,
	});
});

// Send heartbeat
export const sendHeartbeat = expressAsyncHandler(async (req, res) => {
	const { id } = req.params;

	const monitor = await prisma.monitor.findUnique({ where: { id } });
	if (!monitor)
		return res
			.status(StatusCodes.NOT_FOUND)
			.json({ error: "Monitor does not exist" });

	// Record heartbeat time and awake monitor
	await prisma.monitor.update({
		where: { id },
		data: {
			lastHeartbeatAt: new Date(),
			status: "ACTIVE",
		},
	});

	resetTimer(id, monitor.timeout, handleTimerExpiry);

	res.status(StatusCodes.OK).json({ message: "Heartbeat received" });
});

// Pause monitor
export const pauseMonitor = expressAsyncHandler(async (req, res) => {
	const { id } = req.params;

	const monitor = await prisma.monitor.findUnique({ where: { id } });
	if (!monitor)
		return res
			.status(StatusCodes.NOT_FOUND)
			.json({ error: "Monitor does not exist" });

	await prisma.monitor.update({
		where: { id },
		data: { status: "PAUSED" },
	});

	stopTimer(id);

	res.status(StatusCodes.OK).json({ message: "Monitor paused" });
});

// My dev choice -> Check monitor
export const checkMonitor = expressAsyncHandler(async (req, res) => {
	const { id } = req.params;

	const monitor = await prisma.monitor.findUnique({ where: { id } });
	if (!monitor)
		return res
			.status(StatusCodes.NOT_FOUND)
			.json({ error: "Monitor does not exist" });

	const { createdAt, alertEmail, ...rest } = monitor;

	res.status(StatusCodes.OK).json({ monitor: rest });
});
