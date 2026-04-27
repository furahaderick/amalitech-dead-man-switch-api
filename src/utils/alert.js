export const triggerAlert = (id) => {
	console.log({
		ALERT: `DEVICE ${id} IS DOWN!`,
		TIME: new Date().toISOString(),
	});
};
