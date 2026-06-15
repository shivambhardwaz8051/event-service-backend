const Log = require("../models/Log");

exports.getLogs = async (req, res) => {
  const logs = await Log.find();
  res.json(logs);
};

exports.createLog = async (req, res) => {
  const log = new Log(req.body);
  await log.save();
  res.json(log);
};