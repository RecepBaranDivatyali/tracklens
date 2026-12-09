import { execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const androidDir = path.join(root, 'android');
const keystorePropsPath = path.join(androidDir, 'keystore.properties');
const aabPath = path.join(androidDir, 'app/build/outputs/bundle/release/app-release.aab');
const apkPath = path.join(androidDir, 'app/build/outputs/apk/release/app-release.apk');

if (!fs.existsSync(keystorePropsPath)) {
  console.error('HATA: android/keystore.properties bulunamadi.');
  console.error('android/keystore.properties.example dosyasini kopyalayip sifreleri doldurun.');
  process.exit(1);
}

const run = (cmd, cwd = root) => {
  console.log(`\n> ${cmd}`);
  execSync(cmd, { cwd, stdio: 'inherit' });
};

run('node build.js');
run('npx cap copy android');

const gradlew = process.platform === 'win32' ? 'gradlew.bat' : './gradlew';
run(`${gradlew} bundleRelease assembleRelease`, androidDir);

if (!fs.existsSync(aabPath) || !fs.existsSync(apkPath)) {
  console.error('HATA: Release cikti dosyalari olusturulamadi.');
  process.exit(1);
}

const aabMb = (fs.statSync(aabPath).size / (1024 * 1024)).toFixed(2);
const apkMb = (fs.statSync(apkPath).size / (1024 * 1024)).toFixed(2);

console.log('\nImzali release derlemesi tamamlandi:');
console.log(`- AAB: ${aabPath} (${aabMb} MB)`);
console.log(`- APK: ${apkPath} (${apkMb} MB)`);
