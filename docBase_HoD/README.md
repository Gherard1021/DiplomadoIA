# 🏠 House of Dreams Dashboard

Dashboard administrativo para la inmobiliaria **House of Dreams**, construido con React, TypeScript, Vite y AWS Amplify.

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Tecnologías](#-tecnologías)
- [Instalación](#-instalación)
- [Configuración del Entorno](#-configuración-del-entorno)
- [Scripts Disponibles](#-scripts-disponibles)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Arquitectura AWS](#-arquitectura-aws)
- [Despliegue a Producción](#-despliegue-a-producción)
- [Sistema de Diseño](#-sistema-de-diseño)
- [APIs y Funcionalidades](#-apis-y-funcionalidades)

## ✨ Características

- **Dashboard administrativo** para gestión de propiedades inmobiliarias
- **Autenticación** con AWS Cognito
- **CRUD completo** de propiedades
- **Gestión de leads** y potenciales clientes
- **IA para generación** de descripciones de propiedades
- **Sistema responsive** con diseño moderno
- **Multi-idioma** (Español)
- **Gestión de equipo** de trabajo

## 🛠 Tecnologías

### Frontend
- **React 19.1.0** - Framework de JavaScript
- **TypeScript** - Tipado estático
- **Vite 6.3.5** - Build tool y dev server
- **React Router DOM 7.6.0** - Enrutamiento
- **React Icons** - Librería de iconos

### Backend/Cloud
- **AWS Amplify** - Backend as a Service
- **AWS Cognito** - Autenticación y autorización
- **AWS Lambda** - Funciones serverless
- **AWS API Gateway** - APIs REST
- **AWS DynamoDB** - Base de datos NoSQL
- **AWS S3** - Almacenamiento de archivos

### Librerías Adicionales
- **React Image Gallery** - Galería de imágenes
- **React Responsive Carousel** - Carrusel responsive
- **React Toastify** - Notificaciones
- **Swiper** - Carrusel táctil

## 🚀 Instalación

### Prerrequisitos
- Node.js 20.x o superior
- npm o yarn
- AWS CLI configurado
- Amplify CLI

### Clonar el repositorio
```bash
git clone <tu-repositorio-url>
cd house-of-dreams-dashboard
```

### Instalar dependencias
```bash
npm install
# o
yarn install
```

## ⚙️ Configuración del Entorno

### Variables de Entorno
El proyecto utiliza la configuración de Amplify almacenada en:
- `src/amplifyconfiguration.json` - Configuración de servicios AWS
- `src/aws-exports.js` - Exportaciones generadas por Amplify

### Configurar Amplify
```bash
# Instalar Amplify CLI
npm install -g @aws-amplify/cli

# Configurar Amplify
amplify configure

# Vincular con el proyecto existente
amplify pull --appId d25uspjq4q7dwh --envName dev
```

## 📜 Scripts Disponibles

```bash
# Desarrollo local
npm run dev

# Build para producción
npm run build

# Preview del build
npm run preview

# Linting
npm run lint
```

## 📁 Estructura del Proyecto

```
src/
├── 🔐 auth/               # Componentes de autenticación
│   └── RequireAuth.tsx
├── 🔧 api/                 # Servicios API
│   ├── property.ts         # APIs de propiedades
│   ├── leads.ts           # APIs de leads
│   └── team.ts            # APIs de equipo
├── 🎨 components/          # Componentes reutilizables
│   ├── PropertyCard.tsx
│   ├── PropertyFilters.tsx
│   └── AIDescriptionButton.tsx
├── 📄 pages/              # Páginas principales
│   ├── Home.tsx           # Página principal pública
│   ├── Properties.tsx     # Dashboard de propiedades
│   ├── Propiedades.tsx    # Vista pública de propiedades
│   ├── Leads.tsx          # Gestión de leads
│   └── Team.tsx           # Página del equipo
├── 🎨 styles/             # Estilos CSS
│   ├── variables.css      # Variables del sistema de diseño
│   └── [page].css         # Estilos específicos
├── 🔧 types/              # Definiciones TypeScript
│   └── property.ts
└── 🛠 utils/              # Utilidades
    └── share.ts
```

## ☁️ Arquitectura AWS

### APIs Configuradas
- **brokerapi**: Gestión de brokers/agentes
- **propertyApi**: CRUD de propiedades
- **leadsApi**: Gestión de leads
- **aiApi**: Generación de descripciones con IA
- **listusers**: Listado de usuarios

### Servicios utilizados
- **Cognito Identity Pool**: `us-east-1:c1d62e22-796c-4849-adef-be2843ce1148`
- **Región**: `us-east-1`
- **App ID**: `d25uspjq4q7dwh`

## 🚀 Despliegue a Producción

### Pre-requisitos para Despliegue
- [ ] Dominio configurado y verificado
- [ ] Certificado SSL activo
- [ ] Variables de entorno configuradas
- [ ] APIs funcionando correctamente
- [ ] Tests pasando

### Proceso de Despliegue

#### 1. Verificar el Estado del Dominio
```bash
# Verificar estado del dominio en Amplify
aws amplify get-domain-association --app-id d25uspjq4q7dwh --domain-name inmobiliariahod.com

# Verificar registros DNS
aws route53 list-resource-record-sets --hosted-zone-id /hostedzone/Z0330101V54BTMGI57HH
```

#### 2. Build y Despliegue
```bash
# Hacer build local para verificar
npm run build

# Push a la rama main para despliegue automático
git add .
git commit -m "feat: ready for production deployment"
git push origin main
```

#### 3. Configuración de Amplify Hosting
El archivo `amplify.yml` está configurado para:
- Node.js 20
- Build automático con `npm run build`
- Pull de configuración de Amplify
- Deploy en la carpeta `dist/`

### Variables de Entorno de Producción

```bash
# En la consola de Amplify, configurar:
REACT_APP_ENV=production
REACT_APP_API_URL=https://api.inmobiliariahod.com
```

### Monitoring Post-Despliegue
- Verificar que todas las páginas carguen correctamente
- Probar autenticación
- Verificar funcionalidad de APIs
- Comprobar responsive design
- Validar SEO y meta tags

## 🎨 Sistema de Diseño

El proyecto implementa un sistema de diseño unificado:

### Colores Principales
- **Primary**: `#092138` (Azul corporativo)
- **Accent**: `#ff7a1a` (Naranja distintivo)
- **Text**: `#0f172a` (Texto principal)

### Características del Sistema
- Variables CSS unificadas en `variables.css`
- Componentes consistentes
- Responsive design
- Accesibilidad incorporada

Ver [DESIGN_SYSTEM.md](./DESIGN_SYSTEM.md) para más detalles.

## 🔌 APIs y Funcionalidades

### Propiedades
- ✅ Crear nueva propiedad
- ✅ Listar propiedades con filtros
- ✅ Editar propiedad existente
- ✅ Eliminar propiedad
- ✅ Generación de descripción con IA

### Leads
- ✅ Captura de leads desde formularios
- ✅ Gestión de seguimiento
- ✅ Estado de contacto

### Autenticación
- ✅ Login/Logout con Cognito
- ✅ Rutas protegidas
- ✅ Gestión de sesiones

### Equipo
- ✅ Mostrar miembros del equipo
- ✅ Información de contacto
- ✅ Redes sociales

## 🧪 Testing y Calidad

### Linting
```bash
npm run lint
```

### Pre-commit Checklist
- [ ] Código linted sin errores
- [ ] TypeScript sin errores de compilación
- [ ] Build exitoso
- [ ] Rutas funcionando
- [ ] APIs respondiendo

## 🐛 Troubleshooting

### Errores Comunes

**Error: Module not found**
```bash
# Limpiar cache y reinstalar
rm -rf node_modules package-lock.json
npm install
```

**Error: Amplify configuration**
```bash
# Re-pull configuración
amplify pull --appId d25uspjq4q7dwh --envName dev
```

**Error: Build failing**
```bash
# Verificar TypeScript
npx tsc --noEmit
```

## 👥 Equipo de Desarrollo

Para contribuir al proyecto, seguir:
1. Fork del repositorio
2. Crear branch feature: `git checkout -b feature/nueva-funcionalidad`
3. Commit cambios: `git commit -m 'feat: agregar nueva funcionalidad'`
4. Push branch: `git push origin feature/nueva-funcionalidad`
5. Crear Pull Request

## 📞 Soporte

Para soporte técnico, contactar:
- Email: bryangherard@gmail.com
- Documentación: [DESIGN_SYSTEM.md](./DESIGN_SYSTEM.md)

---

**House of Dreams** - Haciendo realidad el sueño de tu hogar 🏠✨
