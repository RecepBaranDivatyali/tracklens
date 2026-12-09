const fs = require('fs');
const path = require('path');

const distDir = path.join(__dirname, 'dist');
if (!fs.existsSync(distDir)) {
  fs.mkdirSync(distDir, { recursive: true });
}

// Copy jszip if available in node_modules
const jszipSrc = path.join(__dirname, 'node_modules', 'jszip', 'dist', 'jszip.min.js');
const jszipDest = path.join(distDir, 'jszip.min.js');
const jszipRootDest = path.join(__dirname, 'jszip.min.js');

if (fs.existsSync(jszipSrc)) {
  fs.copyFileSync(jszipSrc, jszipDest);
  fs.copyFileSync(jszipSrc, jszipRootDest);
  console.log('[✓] jszip.min.js copied to dist/ and root');
} else {
  console.log('[!] Warning: node_modules/jszip not found yet. Run npm install first.');
}

// Copy src/index.html to dist/index.html and root index.html
const indexSrc = path.join(__dirname, 'src', 'index.html');
const indexDest = path.join(distDir, 'index.html');
const indexRootDest = path.join(__dirname, 'index.html');

if (fs.existsSync(indexSrc)) {
  fs.copyFileSync(indexSrc, indexDest);
  fs.copyFileSync(indexSrc, indexRootDest);
  console.log('[✓] src/index.html copied to dist/index.html and root index.html');
}

// Copy privacy-policy.html to dist/privacy.html
const privacySrc = path.join(__dirname, 'privacy-policy.html');
const privacyDest = path.join(distDir, 'privacy.html');
if (fs.existsSync(privacySrc)) {
  fs.copyFileSync(privacySrc, privacyDest);
  console.log('[✓] privacy-policy.html copied to dist/privacy.html');
}

// Sync built web assets to Capacitor Android and iOS public directories
function syncCapacitorPublicDirs(targetDirs, fileNames) {
  for (const relDir of targetDirs) {
    const targetDir = path.join(__dirname, relDir);
    if (!fs.existsSync(targetDir)) {
      console.log(`[!] Skipping missing Capacitor directory: ${relDir}`);
      continue;
    }

    const synced = [];
    for (const fileName of fileNames) {
      const srcFile = path.join(distDir, fileName);
      if (fs.existsSync(srcFile)) {
        fs.copyFileSync(srcFile, path.join(targetDir, fileName));
        synced.push(fileName);
      }
    }
    console.log(`[✓] Synced (${synced.join(', ')}) to ${relDir}`);
  }
}

syncCapacitorPublicDirs(
  [
    path.join('android', 'app', 'src', 'main', 'assets', 'public'),
    path.join('ios', 'App', 'App', 'public')
  ],
  ['index.html', 'jszip.min.js', 'privacy.html']
);

console.log('[✓] Build complete.');
