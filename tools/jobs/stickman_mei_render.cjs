#!/usr/bin/env node
'use strict';
// Render the repo's b5-mei-event-relay stage as a complete silent MP4.
const fs = require('node:fs');
const path = require('node:path');
const {spawn, spawnSync} = require('node:child_process');
const {once} = require('node:events');
const SKILL = '/opt/data/workspace/downloads/DguV01GhUj-/checkouts/stickman-video-director/skills/directing-stickman-videos';
const sharp = require(path.join(SKILL, 'node_modules/sharp'));
const study = require(path.join(SKILL, 'examples/b5-mei-event-relay/render-frame.cjs'));
const args = process.argv.slice(2);
const at = args.indexOf('--output');
if (at < 0 || !args[at + 1]) { console.error('Usage: node stickman_mei_render.cjs --output file.mp4'); process.exit(2); }
const output = path.resolve(args[at + 1]);
fs.mkdirSync(path.dirname(output), {recursive: true});
if (fs.existsSync(output)) fs.unlinkSync(output);
const fps = 30, total = 341;
const child = spawn('ffmpeg', ['-hide_banner','-loglevel','error','-f','image2pipe','-vcodec','png','-framerate',String(fps),'-i','pipe:0','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','2','-movflags','+faststart','-y',output], {stdio:['pipe','ignore','pipe']});
let stderr = '';
child.stderr.on('data', b => stderr += b.toString());
child.stdin.on('error', () => {});
const done = new Promise((resolve, reject) => { child.once('error', reject); child.once('close', code => code === 0 ? resolve() : reject(Error(`ffmpeg ${code}: ${stderr}`))); });
(async () => {
  try {
    for (let i = 0; i < total; i++) {
      const png = await sharp(Buffer.from(study.frame(i / fps))).png().toBuffer();
      if (!child.stdin.write(png)) await once(child.stdin, 'drain');
    }
    child.stdin.end();
    await done;
    const probe = spawnSync('ffprobe', ['-v','error','-show_entries','format=duration,size:stream=codec_name,width,height,nb_frames,r_frame_rate','-of','json',output], {encoding:'utf8'});
    if (probe.status !== 0) throw Error(probe.stderr);
    const meta = JSON.parse(probe.stdout);
    console.log(JSON.stringify({out: output, frames: total, probe: meta}));
  } catch (e) {
    child.kill('SIGTERM');
    console.error(e.stack || e);
    process.exitCode = 1;
  }
})();