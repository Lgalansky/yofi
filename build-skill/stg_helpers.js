  const ribbon = (text) => { const w = 370, n = [...text].length, fs = Math.min(34, Math.round(34 * 13 / Math.max(13, n)));
    return `<svg class="stg-rsvg" viewBox="0 0 ${w} 96" aria-hidden="true"><defs><linearGradient id="stdR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4C86F5"/><stop offset=".5" stop-color="#2A5FDC"/><stop offset="1" stop-color="#1C45B5"/></linearGradient><path id="stdP" d="M 40 60 Q ${w / 2} 28 ${w - 40} 60"/></defs>
      <path d="M4 46 L46 40 L46 84 L4 90 L20 68 Z" fill="#163A99"/><path d="M${w - 4} 46 L${w - 46} 40 L${w - 46} 84 L${w - 4} 90 L${w - 20} 68 Z" fill="#163A99"/>
      <path d="M30 40 L46 40 L46 84 Z" fill="#0F2C7A"/><path d="M${w - 30} 40 L${w - 46} 40 L${w - 46} 84 Z" fill="#0F2C7A"/>
      <path d="M30 30 Q ${w / 2} -4 ${w - 30} 30 L ${w - 30} 76 Q ${w / 2} 42 30 76 Z" fill="url(#stdR)" stroke="#163A99" stroke-width="2"/>
      <path d="M34 34 Q ${w / 2} 2 ${w - 34} 34 L ${w - 34} 40 Q ${w / 2} 9 34 40 Z" fill="#fff" opacity=".28"/>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#123080" opacity=".55" text-anchor="middle" dy="3"><textPath href="#stdP" startOffset="50%"></textPath></text>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#fff" text-anchor="middle"><textPath href="#stdP" startOffset="50%"></textPath></text></svg>`; };
  const burst = (cls, col) => `<svg class="stg-bu ${cls}" viewBox="0 0 40 40" aria-hidden="true"><g stroke="${col}" stroke-width="4.5" stroke-linecap="round"><path d="M20 4v9"/><path d="M6 12l6 6"/><path d="M34 12l-6 6"/></g></svg>`;
  const star = (cls, col) => `<svg class="stg-bu ${cls}" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0 12.4 7.6 20 10 12.4 12.4 10 20 7.6 12.4 0 10 7.6 7.6Z" fill="${col}"/></svg>`;
  const squig = cls => `<svg class="stg-bu ${cls}" viewBox="0 0 30 44" aria-hidden="true"><path d="M8 4c11 0 15 9 6 13S4 27 15 31s12 5 9 9" fill="none" stroke="#EE5A45" stroke-width="4.5" stroke-linecap="round"/></svg>`;
