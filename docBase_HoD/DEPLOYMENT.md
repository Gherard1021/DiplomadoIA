# 🚀 Guía de Despliegue a Producción
## House of Dreams Dashboard

Esta guía detalla el proceso completo para desplegar el dashboard a producción.

## 📋 Pre-requisitos

### ✅ Checklist Pre-Despliegue

#### Dominio y DNS
- [ ] Dominio `inmobiliariahod.com` configurado
- [ ] Registros DNS verificados en Route 53
- [ ] Certificado SSL válido
- [ ] Subdominio configurado (si aplica)

#### Código y Build
- [ ] Código en rama `main` actualizado
- [ ] Build local exitoso (`npm run build`)
- [ ] Tests pasando
- [ ] Linting sin errores (`npm run lint`)
- [ ] TypeScript compilando sin errores

#### AWS Amplify
- [ ] Configuración de Amplify actualizada
- [ ] Variables de entorno configuradas
- [ ] APIs funcionando correctamente
- [ ] Backend sincronizado

## 🔧 Verificaciones Técnicas

### 1. Verificar Estado del Dominio

```bash
# Verificar asociación del dominio en Amplify
aws amplify get-domain-association \
  --app-id d25uspjq4q7dwh \
  --domain-name inmobiliariahod.com \
  --query 'domainAssociation.{Status:domainStatus,Certificate:certificate.type}' \
  --output table
```

**Estados esperados:**
- `Status`: `AVAILABLE`
- `Certificate`: `AMPLIFY_MANAGED`

### 2. Verificar DNS

```bash
# Verificar registros NS en Route 53
aws route53 list-resource-record-sets \
  --hosted-zone-id /hostedzone/Z0330101V54BTMGI57HH \
  --query 'ResourceRecordSets[?Type==`NS`]'

# Verificar propagación DNS
nslookup inmobiliariahod.com
```

### 3. Verificar APIs

```bash
# Test de conectividad a las APIs
curl -I https://enxcud6wm4.execute-api.us-east-1.amazonaws.com/dev
curl -I https://a9jxvx1to6.execute-api.us-east-1.amazonaws.com/dev
curl -I https://8yinggkqqe.execute-api.us-east-1.amazonaws.com/dev
curl -I https://dcoo8dxgq6.execute-api.us-east-1.amazonaws.com/dev
curl -I https://3lic0yw6vh.execute-api.us-east-1.amazonaws.com/dev
```

## 🛠 Proceso de Despliegue

### Paso 1: Preparación Local

```bash
# 1. Actualizar dependencias
npm ci

# 2. Verificar configuración de Amplify
amplify status

# 3. Build local para verificar
npm run build

# 4. Preview local del build
npm run preview
```

### Paso 2: Sincronizar Backend

```bash
# Asegurar que el backend esté actualizado
amplify push

# O si hay cambios pendientes
amplify pull --appId d25uspjq4q7dwh --envName dev
```

### Paso 3: Deploy Automático

```bash
# Commit y push para trigger automático
git add .
git commit -m "feat: production deployment v$(date +%Y%m%d-%H%M)"
git push origin main
```

### Paso 4: Configuración en Consola AWS

#### Variables de Entorno (Amplify Console)
```env
# Ambiente
NODE_ENV=production
REACT_APP_ENV=production

# URLs de API (si aplica)
REACT_APP_API_BASE_URL=https://api.inmobiliariahod.com

# Configuraciones específicas
REACT_APP_AMPLIFY_APP_ID=d25uspjq4q7dwh
REACT_APP_REGION=us-east-1
```

#### Build Settings (`amplify.yml`)
```yaml
version: 1
applications:
  - appRoot: .
    frontend:
      phases:
        preBuild:
          commands:
            - "export NVM_DIR=\"$HOME/.nvm\""
            - ". \"$NVM_DIR/nvm.sh\""
            - "nvm install 20 && nvm use 20"
            - "node -v && npm -v"
            - "npx -y @aws-amplify/cli@14.x pull --yes --appId d25uspjq4q7dwh --envName dev --amplify '{\"appId\":\"d25uspjq4q7dwh\",\"envName\":\"dev\"}' --frontend '{\"frontend\":\"javascript\",\"framework\":\"react\",\"config\":{\"SourceDir\":\"src\",\"DistributionDir\":\"dist\",\"BuildCommand\":\"npm run build\",\"StartCommand\":\"npm run dev\"}}'"
            - "npm ci --no-audit --progress=false"
        build:
          commands:
            - "npm run build"
      artifacts:
        baseDirectory: dist
        files: ["**/*"]
      cache:
        paths: ["node_modules/**/*"]
```

## 🔍 Verificaciones Post-Despliegue

### 1. Funcionalidad Básica
- [ ] Sitio carga en `https://inmobiliariahod.com`
- [ ] Certificado SSL válido (candado verde)
- [ ] Páginas principales cargan sin errores
- [ ] Responsive design funciona

### 2. Autenticación
- [ ] Login funciona
- [ ] Logout funciona
- [ ] Rutas protegidas redirigen correctamente
- [ ] Sesión persiste correctamente

### 3. Funcionalidades de Negocio
- [ ] Lista de propiedades carga
- [ ] Filtros de propiedades funcionan
- [ ] Formulario de contacto envía
- [ ] Página de equipo muestra información
- [ ] Dashboard administrativo funciona

### 4. Performance y SEO
- [ ] Tiempo de carga < 3 segundos
- [ ] Meta tags correctos
- [ ] Open Graph configurado
- [ ] Sitemap accesible
- [ ] Robots.txt configurado

### 5. APIs y Integraciónes
- [ ] Todas las APIs responden
- [ ] CORS configurado correctamente
- [ ] Autenticación de APIs funciona
- [ ] Error handling funciona

## 🚨 Rollback Plan

En caso de problemas críticos:

### Rollback Inmediato
```bash
# Opción 1: Revertir commit
git revert HEAD
git push origin main

# Opción 2: Rollback desde Amplify Console
# 1. Ir a AWS Amplify Console
# 2. Seleccionar el deploy anterior
# 3. Hacer click en "Promote to main"
```

### Rollback de Backend
```bash
# Si hay problemas con las APIs
amplify env checkout dev
amplify push
```

## 📊 Monitoring y Alertas

### Métricas a Monitorear
- Tiempo de respuesta del sitio
- Errores 4xx/5xx
- Disponibilidad (uptime)
- Tráfico de usuarios
- Errores de JavaScript

### Tools de Monitoring
- AWS CloudWatch (métricas de Amplify)
- Google Analytics (tráfico)
- Console del navegador (errores JS)

### Alertas Recomendadas
```bash
# CloudWatch Alarms para:
# - Error rate > 5%
# - Response time > 5 segundos
# - Availability < 99%
```

## 🔧 Troubleshooting

### Problemas Comunes

#### 1. Dominio No Resuelve
```bash
# Verificar registros DNS
dig inmobiliariahod.com

# Verificar nameservers
whois inmobiliariahod.com
```

#### 2. Build Falla
```bash
# Limpiar cache
npm run build -- --force

# Verificar logs en Amplify Console
# Sección: Build logs
```

#### 3. APIs No Responden
```bash
# Verificar estado de APIs
aws lambda list-functions --region us-east-1

# Verificar logs de CloudWatch
aws logs describe-log-groups --region us-east-1
```

#### 4. Problemas de CORS
```javascript
// Verificar configuración en las funciones Lambda
const headers = {
  'Access-Control-Allow-Origin': 'https://inmobiliariahod.com',
  'Access-Control-Allow-Headers': 'Content-Type,Authorization',
  'Access-Control-Allow-Methods': 'GET,POST,PUT,DELETE,OPTIONS'
};
```

## 📞 Contactos de Emergencia

### Equipo Técnico
- **Desarrollador Principal**: bryan@inmobiliariahod.com
- **AWS Support**: [AWS Console](https://console.aws.amazon.com/support/)
- **DNS Provider**: [Configuración Route 53](https://console.aws.amazon.com/route53/)

### Escalación
1. **Primer Nivel**: Desarrollador del proyecto
2. **Segundo Nivel**: AWS Support (si cuenta empresarial)
3. **Tercer Nivel**: Consultor AWS externo

---

## 📚 Recursos Adicionales

- [AWS Amplify Documentation](https://docs.amplify.aws/)
- [React Production Build](https://create-react-app.dev/docs/production-build/)
- [DNS Troubleshooting](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/troubleshooting-domain-registration.html)

---

**Última actualización**: Febrero 2026
**Versión**: 1.0.0