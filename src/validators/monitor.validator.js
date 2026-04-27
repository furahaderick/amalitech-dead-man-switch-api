import Joi from "joi";

export const createMonitorSchema = Joi.object({
    id: Joi.string().required(),
    timeout: Joi.number().greater(0).required(),
    alert_email: Joi.string().email().required()
})