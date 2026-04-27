import { StatusCodes } from "http-status-codes";

export const errorHandler = (err, req, res, next) => {
	console.error(err.stack);
	res.status(StatusCodes.INTERNAL_SERVER_ERROR).send("Internal server error");
};

export const validationErrorHandler = (err, req, res, next) => {
	if (
		err.name === "ValidationError" ||
		err.statusCode === StatusCodes.BAD_REQUEST
	) {
		return res.status(StatusCodes.BAD_REQUEST).json({
			error: { message: err.message || "Validation error" },
		});
	}
	next(err);
};
