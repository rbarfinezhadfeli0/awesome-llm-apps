# Footer.js Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/web/src/components/Footer.js`
**Size:** 1988 bytes
**Last Modified:** 2025-11-15T12:51:45.688494
**Extension:** `.js`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** JavaScript
- **Lines:** 51
- **Characters:** 1985

## Source Code
```javascript
import React from 'react';

const Footer = () => {
   const currentYear = new Date().getFullYear();
   return (
      <footer className="bg-black border-t border-gray-800 pt-8 pb-6 relative overflow-hidden">
         <div
            className="absolute inset-0 opacity-5"
            style={{
               backgroundImage:
                  'repeating-linear-gradient(45deg, #333 0, #333 1px, transparent 0, transparent 10px)',
               zIndex: 0,
            }}
         ></div>
         <div
            className="absolute bottom-0 left-0 w-full h-40 opacity-5"
            style={{
               backgroundImage: 'radial-gradient(circle at 15% 85%, #10B981 0, transparent 60%)',
            }}
         ></div>
         <div className="container mx-auto px-4 relative z-10">
            <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
               <div className="col-span-3">
                  <div className="flex items-center mb-0">
                     <span
                        className="text-2xl filter drop-shadow-lg mr-2"
                        style={{
                           textShadow: '0 0 10px rgba(16, 185, 129, 0.5)',
                           fontSize: '1.75rem',
                        }}
                     >
                        🦉
                     </span>
                     <span className="text-xl font-bold text-gray-100">
                        <span className="text-emerald-400">Bei</span>fong
                     </span>
                  </div>
                  <p className="text-gray-400 text-sm mb-0">
                     Your Junk-Free, Personalized Informations and Podcasts.
                  </p>
               </div>
            </div>
            <div className="pt-0 mt-0  text-center sm:flex sm:justify-between sm:text-left">
               <p className="text-gray-400 text-sm">&copy; {currentYear} Beifong.</p>
            </div>
         </div>
      </footer>
   );
};

export default Footer;

```

## Overview

This JavaScript/TypeScript file contains:
- 0 class(es)
- 0 function(s)
- 1 arrow function(s)
- 1 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `react`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/web/src/components/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/web/src/components/index.md)

**Potential test file:** `Footer_test.js`

