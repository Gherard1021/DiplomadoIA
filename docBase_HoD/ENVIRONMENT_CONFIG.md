# 🔧 Configuración de Entornos
## House of Dreams Dashboard

Esta documentación explica la configuración de entornos para desarrollo y producción.

## 📋 Entornos Disponibles

- **Development**: Entorno local y de desarrollo
- **Production**: Entorno de producción en `inmobiliariahod.com`

## 🛠 Desarrollo (Local)

### Variables de Entorno
```env
# .env.local (no commitear)
NODE_ENV=development
VITE_APP_ENV=development

# AWS Configuration (desde amplify pull)
VITE_AWS_PROJECT_REGION=us-east-1
VITE_AWS_COGNITO_IDENTITY_POOL_ID=us-east-1:c1d62e22-796c-4849-adef-be2843ce1148
VITE_AMPLIFY_APP_ID=d25uspjq4q7dwh
```

### Configuración de APIs
```typescript
// src/config/development.ts
export const developmentConfig = {
  aws: {
    region: 'us-east-1',
    apis: {
      propertyApi: 'https://a9jxvx1to6.execute-api.us-east-1.amazonaws.com/dev',
      leadsApi: 'https://8yinggkqqe.execute-api.us-east-1.amazonaws.com/dev',
      brokerApi: 'https://enxcud6wm4.execute-api.us-east-1.amazonaws.com/dev',
      aiApi: 'https://dcoo8dxgq6.execute-api.us-east-1.amazonaws.com/dev',
      listUsers: 'https://3lic0yw6vh.execute-api.us-east-1.amazonaws.com/dev'
    }
  },
  app: {
    name: 'House of Dreams Dashboard',
    version: '1.0.0',
    baseUrl: 'http://localhost:5173',
    apiTimeout: 10000,
    retryAttempts: 3
  },
  features: {
    debugging: true,
    analytics: false,
    errorReporting: false
  }
};
```

### Comandos de Desarrollo
```bash
# Iniciar desarrollo
npm run dev

# Con puerto específico
npm run dev -- --port 3000

# Con host específico  
npm run dev -- --host 0.0.0.0
```

## 🚀 Producción

### Variables de Entorno en Amplify Console
```env
# Environment variables en AWS Amplify
NODE_ENV=production
VITE_APP_ENV=production

# AWS Configuration
VITE_AWS_PROJECT_REGION=us-east-1
VITE_AWS_COGNITO_IDENTITY_POOL_ID=us-east-1:c1d62e22-796c-4849-adef-be2843ce1148
VITE_AMPLIFY_APP_ID=d25uspjq4q7dwh

# URLs de producción
VITE_APP_BASE_URL=https://inmobiliariahod.com
VITE_APP_API_BASE_URL=https://api.inmobiliariahod.com

# Analytics y Monitoring
VITE_GA_TRACKING_ID=G-XXXXXXXXXX
VITE_ENABLE_ANALYTICS=true
VITE_ENABLE_ERROR_REPORTING=true
```

### Configuración de APIs de Producción
```typescript
// src/config/production.ts
export const productionConfig = {
  aws: {
    region: 'us-east-1',
    apis: {
      propertyApi: 'https://a9jxvx1to6.execute-api.us-east-1.amazonaws.com/prod',
      leadsApi: 'https://8yinggkqqe.execute-api.us-east-1.amazonaws.com/prod',
      brokerApi: 'https://enxcud6wm4.execute-api.us-east-1.amazonaws.com/prod',
      aiApi: 'https://dcoo8dxgq6.execute-api.us-east-1.amazonaws.com/prod',
      listUsers: 'https://3lic0yw6vh.execute-api.us-east-1.amazonaws.com/prod'
    }
  },
  app: {
    name: 'House of Dreams',
    version: '1.0.0',
    baseUrl: 'https://inmobiliariahod.com',
    apiTimeout: 30000,
    retryAttempts: 5
  },
  features: {
    debugging: false,
    analytics: true,
    errorReporting: true
  },
  performance: {
    enableServiceWorker: true,
    enablePrefetch: true,
    enableImageOptimization: true
  }
};
```

## ⚙️ Configuración Dinámica

### Config Manager
```typescript
// src/config/index.ts
interface Config {
  aws: {
    region: string;
    apis: Record<string, string>;
  };
  app: {
    name: string;
    version: string;
    baseUrl: string;
    apiTimeout: number;
    retryAttempts: number;
  };
  features: {
    debugging: boolean;
    analytics: boolean;
    errorReporting: boolean;
  };
}

const getConfig = (): Config => {
  const env = import.meta.env.VITE_APP_ENV || 'development';
  
  switch (env) {
    case 'production':
      return productionConfig;
    case 'development':
    default:
      return developmentConfig;
  }
};

export const config = getConfig();
export default config;
```

### Uso en Componentes
```typescript
// src/api/apiClient.ts
import config from '@/config';

const apiClient = axios.create({
  timeout: config.app.apiTimeout,
  baseURL: config.aws.apis.propertyApi,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Interceptor para retry
apiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    const { retryAttempts } = config.app;
    
    if (error.config && !error.config.__retryCount) {
      error.config.__retryCount = 0;
    }
    
    if (error.config.__retryCount < retryAttempts) {
      error.config.__retryCount++;
      return apiClient.request(error.config);
    }
    
    return Promise.reject(error);
  }
);
```

## 🔐 Seguridad en Producción

### Headers de Seguridad
```javascript
// En amplify.yml o configuración del servidor
const securityHeaders = {
  'X-Frame-Options': 'DENY',
  'X-Content-Type-Options': 'nosniff',
  'X-XSS-Protection': '1; mode=block',
  'Referrer-Policy': 'strict-origin-when-cross-origin',
  'Content-Security-Policy': `
    default-src 'self';
    script-src 'self' 'unsafe-inline' https://cognito-idp.us-east-1.amazonaws.com;
    style-src 'self' 'unsafe-inline';
    img-src 'self' data: https:;
    connect-src 'self' https://*.amazonaws.com https://*.execute-api.us-east-1.amazonaws.com;
    font-src 'self';
  `.replace(/\s+/g, ' ').trim()
};
```

### Variables Sensibles
```bash
# NUNCA commitear estas variables
AWS_ACCESS_KEY_ID=XXXXXXXXXXXXXXXXXXXX
AWS_SECRET_ACCESS_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
JWT_SECRET=your-super-secret-jwt-key
DATABASE_PASSWORD=your-database-password
```

## 📊 Monitoreo por Entorno

### Desarrollo
```typescript
// src/utils/logger.ts
const logger = {
  info: (message: string, data?: any) => {
    if (config.features.debugging) {
      console.log(`[INFO] ${message}`, data);
    }
  },
  error: (message: string, error?: any) => {
    if (config.features.debugging) {
      console.error(`[ERROR] ${message}`, error);
    }
  },
  warn: (message: string, data?: any) => {
    if (config.features.debugging) {
      console.warn(`[WARN] ${message}`, data);
    }
  }
};
```

### Producción
```typescript
// src/utils/analytics.ts
import { config } from '@/config';

export const trackEvent = (event: string, properties?: Record<string, any>) => {
  if (config.features.analytics) {
    // Google Analytics
    gtag('event', event, properties);
    
    // AWS CloudWatch (opcional)
    // sendMetricToCloudWatch(event, properties);
  }
};

export const trackError = (error: Error, context?: string) => {
  if (config.features.errorReporting) {
    // Sentry o servicio similar
    console.error(`Error in ${context}:`, error);
    
    // Enviar a servicio de monitoring
    // Sentry.captureException(error);
  }
};
```

## 🧪 Testing por Entorno

### Jest Configuration
```javascript
// jest.config.js
module.exports = {
  testEnvironment: 'jsdom',
  setupFilesAfterEnv: ['<rootDir>/src/setupTests.ts'],
  testMatch: [
    '<rootDir>/src/**/__tests__/**/*.{js,jsx,ts,tsx}',
    '<rootDir>/src/**/*.{test,spec}.{js,jsx,ts,tsx}'
  ],
  moduleNameMapping: {
    '^@/(.*)$': '<rootDir>/src/$1'
  },
  globals: {
    'import.meta': {
      env: {
        VITE_APP_ENV: 'test'
      }
    }
  }
};
```

### Test Configuration
```typescript
// src/config/test.ts
export const testConfig = {
  aws: {
    region: 'us-east-1',
    apis: {
      propertyApi: 'http://localhost:3001/dev',
      leadsApi: 'http://localhost:3002/dev',
      // Mock APIs para testing
    }
  },
  app: {
    name: 'House of Dreams Test',
    version: '1.0.0-test',
    baseUrl: 'http://localhost:3000',
    apiTimeout: 5000,
    retryAttempts: 1
  },
  features: {
    debugging: true,
    analytics: false,
    errorReporting: false
  }
};
```

## 🔄 Migración de Configuraciones

### Script de Migración
```bash
#!/bin/bash
# scripts/migrate-config.sh

echo "Migrando configuraciones..."

# Backup configuración actual
cp src/amplifyconfiguration.json src/amplifyconfiguration.json.bak

# Aplicar nueva configuración
amplify pull --appId d25uspjq4q7dwh --envName prod

# Verificar configuración
npm run build

if [ $? -eq 0 ]; then
  echo "✅ Migración exitosa"
else
  echo "❌ Error en migración, restaurando backup"
  cp src/amplifyconfiguration.json.bak src/amplifyconfiguration.json
fi
```

## 📞 Troubleshooting

### Problemas Comunes

#### 1. Variables no se Cargan
```bash
# Verificar variables en tiempo de build
npm run build -- --mode production

# Verificar en runtime
console.log('Environment:', import.meta.env.MODE);
```

#### 2. APIs no Responden
```bash
# Test de conectividad
curl -I https://a9jxvx1to6.execute-api.us-east-1.amazonaws.com/dev

# Verificar configuración
npm run dev -- --debug
```

#### 3. CORS Issues
```javascript
// Verificar origen en requests
const origin = window.location.origin;
console.log('Current origin:', origin);

// Debe coincidir con configuración CORS en APIs
```

---

## 📚 Referencias

- [Vite Environment Variables](https://vitejs.dev/guide/env-and-mode.html)
- [AWS Amplify Environment Variables](https://docs.amplify.aws/cli/reference/envs/)
- [React Environment Variables](https://create-react-app.dev/docs/adding-custom-environment-variables/)

---

**Última actualización**: Febrero 2026