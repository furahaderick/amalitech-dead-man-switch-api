const timers = new Map();

export const startTimer = (id, timeOut, onExpire) => {
	clearExistingTimer(id);

	const timer = setTimeout(() => {
		onExpire(id);
	}, timeOut * 1000);

	timers.set(id, timer);
};

export const resetTimer = (id, timeOut, onExpire) => {
	startTimer(id, timeOut, onExpire);
};

export const stopTimer = (id) => {
	clearExistingTimer(id);
};

const clearExistingTimer = (id) => {
	if (timers.has(id)) {
		clearTimeout(timers.get(id));
		timers.delete(id);
	}
};
