'use strict';
// The free space of the system drive, in GB.

const fs = require('fs');

function freeGB() {
  if (process.env.AGENTJIG_FREE_GB) return Number(process.env.AGENTJIG_FREE_GB);
  const drive = process.platform === 'win32' ? `${process.env.SystemDrive || 'C:'}\\` : '/';
  const disk = fs.statfsSync(drive);
  return (disk.bavail * disk.bsize) / 2 ** 30;
}

module.exports = { freeGB };
