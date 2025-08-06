from rembg import remove
import streamlit as st

supported_file_types=['.png','.jpg','.jpeg']

def main():
    uploaded_file=st.file_uploader(":red[choose and upload image file here]",type=supported_file_types)

    if uploaded_file is not None:
        remove_button=st.button("remove background")
        if remove_button:
            with st.spinner("Removing background"):
                image=uploaded_file.read()
                out_img=remove(image)
                
                col1,col2=st.columns(2)
                with col1:
                    st.image(image,caption='original image',use_column_width=True)
                with col2:
                    st.image(out_img,caption='Image with background remove',use_column_width=True)
                    st.download_button(label="download",data=out_img,file_name="output.png")
if __name__=='__main__':
    main()                    
 
    