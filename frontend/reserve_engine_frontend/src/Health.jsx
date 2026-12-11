import React from 'react'
import { useEffect, useState } from "react";

const Health = () => {
     const [data, setData] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadhealth(){
        try{
            const response = await fetch('http://127.0.0.1:8000/health')
        }
    }
  }, []);
  return (
    
  )
}

export default Health