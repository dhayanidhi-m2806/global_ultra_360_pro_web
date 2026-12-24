import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'com.letsgametech.globalultra360pro',
  appName: 'Global Ultra 360 Pro',
  webDir: 'dist',
  bundledWebRuntime: false,
  android: {
    allowMixedContent: false,
    captureInput: true,
    webContentsDebuggingEnabled: false
  },
  plugins: {
    Geolocation: {
      permissions: ['location']
    }
  }
};

export default config;
